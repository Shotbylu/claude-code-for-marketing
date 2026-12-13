-- Each run attaches the source databases read-only and loads the chosen CSV
-- rows into requests. Materialise the cohort before joining any report tables.
CREATE TEMP TABLE cohort AS
SELECT r.case_id, r.as_of, r.decision_deadline, r.budget_usd, r.objective,
       r.success_event, r.secondary_metric, r.secondary_operator, r.secondary_limit_pct,
       s.scope_id, s.region, s.platform, s.channel, s.audience, s.age_band, s.eligible,
       s.max_spend_usd AS scope_cap_usd, a.brand, a.ad_id, a.media_path, a.ad_copy, a.cta,
       d.delivery_id, d.delivery_date, d.spend_usd, d.impressions, d.clicks, d.video_starts
FROM requests r
JOIN case_scopes s USING (case_id)
JOIN delivery_report d USING (scope_id)
JOIN ads a ON a.ad_id = d.ad_id AND a.campaign_id = r.campaign_id AND a.brand = r.brand
WHERE d.delivery_date <= r.as_of;

-- A report is a snapshot. Pick its latest visible revision BEFORE testing
-- availability, so an open review cannot silently fall back to an older value.
CREATE TEMP TABLE events AS
SELECT o.*, c.as_of, c.success_event,
       ROW_NUMBER() OVER (PARTITION BY o.delivery_id, o.stage, o.event
           ORDER BY o.reported_on DESC, CAST(substr(o.report_id,16) AS INTEGER) DESC) AS rev
FROM outcome_reports o JOIN cohort c USING (delivery_id)
WHERE o.reported_on <= c.as_of;

CREATE TEMP TABLE quality AS
SELECT g.*, ROW_NUMBER() OVER (PARTITION BY g.delivery_id, g.metric
       ORDER BY g.reported_on DESC, CAST(substr(g.report_id,18) AS INTEGER) DESC) AS rev
FROM secondary_reports g JOIN cohort c USING (delivery_id)
WHERE g.reported_on <= c.as_of AND g.metric = c.secondary_metric;

-- Limits are amendments. A future effective date cannot unlock today's spend.
CREATE TEMP TABLE caps AS
SELECT l.*, ROW_NUMBER() OVER (PARTITION BY l.scope_id, l.ad_id
       ORDER BY l.effective_on DESC, l.reported_on DESC, CAST(substr(l.limit_id,10) AS INTEGER) DESC) AS rev
FROM ad_limits l JOIN (SELECT DISTINCT scope_id, ad_id, as_of FROM cohort) c
  USING (scope_id, ad_id)
WHERE l.effective_on <= c.as_of AND l.reported_on <= c.as_of;

-- Strict confirmation requires an explicit settlement date on a populated row.
-- The separate reported view follows sample_output.csv when that date is blank.
CREATE TEMP TABLE evidence AS
SELECT c.*, f.event AS funnel_event, f.report_id AS funnel_id,
       CASE WHEN f.settles_on IS NULL OR f.settles_on <= c.as_of THEN f.count END AS funnel_count,
       o.report_id AS outcome_id, o.reported_on AS outcome_reported, o.settles_on AS outcome_settles,
       o.measurement_definition,
       CASE WHEN o.settles_on > c.as_of THEN 'pending'
            WHEN o.count IS NULL THEN 'unavailable'
            WHEN o.settles_on <= c.as_of THEN 'confirmed' ELSE 'undated' END AS outcome_status,
       CASE WHEN o.settles_on <= c.as_of THEN o.count END AS confirmed_outcomes,
       CASE WHEN o.settles_on IS NULL OR o.settles_on <= c.as_of THEN o.count END AS reported_outcomes,
       g.report_id AS guardrail_id, g.reported_on AS guardrail_reported, g.settles_on AS guardrail_settles,
       g.window_days, g.numerator, g.denominator,
       CASE WHEN g.settles_on > c.as_of THEN 'pending'
            WHEN g.numerator IS NULL OR COALESCE(g.denominator,0) <= 0 THEN 'unavailable'
            WHEN g.settles_on <= c.as_of THEN 'confirmed' ELSE 'undated' END AS guardrail_status,
       l.limit_id, l.max_spend_usd AS ad_cap_usd, l.remaining_capacity, l.effective_on, l.reason
FROM cohort c
LEFT JOIN events o ON o.delivery_id=c.delivery_id AND o.stage='outcome'
                   AND o.event=c.success_event AND o.rev=1
LEFT JOIN events f ON f.delivery_id=c.delivery_id AND f.stage='funnel'
                   AND f.event <> 'dashboard_display_count' AND f.rev=1
LEFT JOIN quality g ON g.delivery_id=c.delivery_id AND g.rev=1
LEFT JOIN caps l ON l.ad_id=c.ad_id AND l.scope_id=c.scope_id AND l.rev=1;

-- Each selected ad in a scope has one delivery. Python verifies this invariant.
-- Division never turns an absent denominator or a measured zero into a free lead.
CREATE TEMP TABLE scores AS
WITH rates AS (
    SELECT e.*, spend_usd / NULLIF(confirmed_outcomes,0) AS confirmed_cpa_usd,
           spend_usd / NULLIF(reported_outcomes,0) AS cpa_usd,
           CASE WHEN guardrail_status IN ('undated','confirmed')
                THEN 100.0 * numerator / denominator END AS guardrail_pct
    FROM evidence e
), flags AS (
    SELECT r.*,
           CASE secondary_operator WHEN '<=' THEN guardrail_pct <= secondary_limit_pct
                WHEN '>=' THEN guardrail_pct >= secondary_limit_pct
                WHEN '<' THEN guardrail_pct < secondary_limit_pct
                WHEN '>' THEN guardrail_pct > secondary_limit_pct
                WHEN '=' THEN guardrail_pct = secondary_limit_pct END AS passes,
           CASE WHEN cpa_usd IS NOT NULL THEN
               RANK() OVER (PARTITION BY case_id, scope_id ORDER BY cpa_usd IS NULL, cpa_usd) END AS cost_rank
    FROM rates r
)
SELECT *, CASE WHEN cost_rank=1 AND passes=0 THEN 1 ELSE 0 END AS cheapest_fails,
       CASE WHEN eligible=0 THEN 'ineligible'
            WHEN COALESCE(scope_cap_usd,0)<=0 OR ad_cap_usd<=0 OR remaining_capacity<=0 THEN 'closed'
            WHEN outcome_status IN ('pending','unavailable') THEN outcome_status
            WHEN reported_outcomes=0 THEN 'zero outcomes'
            WHEN passes IS NULL THEN guardrail_status
            WHEN passes=0 THEN 'fails' ELSE 'clears' END AS reported_decision
FROM flags;
