-- Use only segments visible at cutoff. Measure retention to the reported
-- endpoint, which can be well before the end of the corresponding MP4.
CREATE TEMP TABLE segments AS
WITH seen AS (
    SELECT c.case_id, c.scope_id, c.region, c.eligible, c.ad_id, c.media_path,
           v.*, FIRST_VALUE(v.playbacks_at_start) OVER w AS initial_plays,
           MIN(v.segment_start_ms) OVER w AS first_ms
    FROM cohort c JOIN video_segment_metrics v USING (delivery_id)
    WHERE v.reported_on <= c.as_of
    WINDOW w AS (PARTITION BY v.delivery_id ORDER BY v.segment_start_ms)
)
SELECT *, 100.0*playbacks_at_end/NULLIF(initial_plays,0) AS retained_pct,
       playbacks_at_start-playbacks_at_end AS lost,
       100.0*cta_clicks/NULLIF(playbacks_at_start,0) AS clicks_per_100_starts,
       1000.0*cta_clicks/NULLIF(segment_end_ms-segment_start_ms,0) AS clicks_per_second
FROM seen ORDER BY delivery_id, segment_start_ms;
