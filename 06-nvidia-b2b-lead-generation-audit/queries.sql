-- Run via analysis.py after ../portfolio/base.sql.
-- A dashboard zero is a funnel placeholder. Keep it outside success counts.
CREATE TEMP TABLE audit AS
SELECT s.case_id,s.as_of,s.ad_id,s.delivery_id,s.funnel_count AS forms,
       d.count AS dashboard_display, d.report_id AS dashboard_id,
       p.report_id AS review_id, p.settles_on AS review_due, s.outcome_id,
       s.outcome_reported, s.outcome_status, s.measurement_definition,
       s.reported_outcomes, s.confirmed_outcomes, s.spend_usd, s.cpa_usd, s.guardrail_pct,
       CASE WHEN s.outcome_status='pending' THEN 'await review'
            WHEN s.reported_outcomes=0 AND p.settles_on<=s.as_of
                 AND s.outcome_reported>=p.settles_on THEN 'final zero after review'
            WHEN s.reported_outcomes>0 THEN 'reported downloads'
            ELSE 'check source' END AS finding
FROM scores s
LEFT JOIN events d ON s.delivery_id=d.delivery_id AND d.event='dashboard_display_count' AND d.rev=1
LEFT JOIN events p ON s.delivery_id=p.delivery_id AND p.event=s.success_event AND p.settles_on IS NOT NULL
WHERE s.eligible=1 ORDER BY length(s.case_id),s.case_id,s.ad_id;
CREATE TEMP VIEW options AS SELECT * FROM scores;
