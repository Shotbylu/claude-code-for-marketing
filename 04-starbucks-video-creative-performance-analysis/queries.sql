-- Run via analysis.py after ../portfolio/base.sql and ../portfolio/video.sql.
-- Segment-level data for the pickup creative in the eligible Seattle audience.
CREATE TEMP TABLE moments AS
SELECT segment_report_id, delivery_id, segment_start_ms/1000.0 AS start_s,
       segment_end_ms/1000.0 AS end_s, playbacks_at_start, playbacks_at_end,
       retained_pct, lost, 100.0*lost/playbacks_at_start AS loss_pct, cta_clicks,
       100.0*cta_clicks/SUM(cta_clicks) OVER () AS click_share_pct,
       clicks_per_second, clicks_per_100_starts
FROM segments WHERE eligible=1 AND region='Seattle' AND ad_id='ad_13'
ORDER BY segment_start_ms;
CREATE TEMP VIEW options AS SELECT * FROM scores;
