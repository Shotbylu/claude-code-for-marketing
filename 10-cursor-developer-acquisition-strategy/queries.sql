-- Run via analysis.py after ../portfolio/base.sql and ../portfolio/video.sql.
-- A qualifying review requires passing tests AND submission. Use the correct
-- denominator for the separate failure rate. Video is diagnostic only.
CREATE TEMP TABLE review_cost AS
SELECT s.*, 100.0*reported_outcomes/NULLIF(funnel_count,0) AS open_to_submission_pct,
       v.segment_end_ms AS observed_ms,v.retained_pct
FROM scores s LEFT JOIN segments v ON v.delivery_id=s.delivery_id
 AND v.segment_end_ms=(SELECT MAX(segment_end_ms) FROM segments t WHERE t.delivery_id=s.delivery_id)
WHERE s.eligible=1 ORDER BY s.region,cost_rank;
CREATE TEMP VIEW options AS SELECT * FROM review_cost;
