-- Run via analysis.py after ../portfolio/base.sql.
-- Recreate the bad join deliberately, then compare it with a single record
-- per delivery. The latest signed review replaces the cumulative snapshot.
CREATE TEMP TABLE revisions AS
SELECT c.delivery_id, c.ad_id, e.report_id, e.reported_on, e.count, e.rev,
       e.measurement_definition
FROM cohort c JOIN events e USING (delivery_id)
WHERE c.eligible=1 AND e.stage='outcome' AND e.event=c.success_event
ORDER BY c.delivery_id, e.reported_on;

CREATE TEMP TABLE reconciliation AS
WITH raw AS (
    SELECT c.delivery_id, COUNT(*) AS joined_rows, SUM(c.spend_usd) AS repeated_spend_usd,
           SUM(CASE WHEN e.event=c.success_event THEN e.count END) AS stacked_snapshots
    FROM cohort c JOIN events e USING (delivery_id) JOIN quality g USING (delivery_id)
    WHERE c.eligible=1 GROUP BY c.delivery_id
)
SELECT s.ad_id,s.delivery_id,s.funnel_count AS scheduled,raw.joined_rows,
       raw.repeated_spend_usd,s.spend_usd,raw.stacked_snapshots,s.reported_outcomes,
       raw.stacked_snapshots-s.reported_outcomes AS excess_outcomes,
       s.numerator AS failures,s.denominator AS reviewed,s.guardrail_pct,s.cpa_usd
FROM raw JOIN scores s USING (delivery_id) ORDER BY s.ad_id;
CREATE TEMP VIEW options AS SELECT * FROM scores WHERE eligible=1;
