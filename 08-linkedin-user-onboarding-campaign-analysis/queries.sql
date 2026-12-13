-- Run via analysis.py after ../portfolio/base.sql.
-- Inspect the event vocabulary across LinkedIn deliveries. No install event
-- is present. Use draft creation and first verified publication for activation.
CREATE TEMP TABLE event_inventory AS
SELECT o.stage,o.event,COUNT(DISTINCT o.delivery_id) AS deliveries
FROM ads a JOIN delivery_report d USING (ad_id) JOIN outcome_reports o USING (delivery_id)
WHERE a.brand='LinkedIn' GROUP BY o.stage,o.event ORDER BY o.stage,o.event;

CREATE TEMP TABLE activation AS
SELECT region, scope_id, ad_id, impressions, clicks, funnel_count AS drafts,
       reported_outcomes AS publications, spend_usd, cpa_usd, guardrail_pct,
       100.0*clicks/impressions AS click_pct, 100.0*funnel_count/clicks AS draft_pct,
       100.0*reported_outcomes/funnel_count AS activation_pct,
       100.0*reported_outcomes/clicks AS click_to_publish_pct
FROM scores WHERE eligible=1 ORDER BY cpa_usd;
CREATE TEMP VIEW options AS SELECT * FROM scores;
