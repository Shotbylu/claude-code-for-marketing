-- Run via analysis.py after ../portfolio/base.sql.
-- Aggregate approved audience records first. This is an observed funnel,
-- including historical ads that cannot receive new funds.
CREATE TEMP TABLE funnel AS
WITH totals AS (
    SELECT region, SUM(impressions) AS views, SUM(clicks) AS clicks,
           SUM(funnel_count) AS bookings, SUM(reported_outcomes) AS drives,
           SUM(spend_usd) AS spend_usd
    FROM scores WHERE eligible=1 GROUP BY region
), levels AS (
    SELECT * FROM totals UNION ALL
    SELECT 'Combined',SUM(views),SUM(clicks),SUM(bookings),SUM(drives),SUM(spend_usd) FROM totals
)
SELECT *, 100.0*(views-clicks)/views AS impression_loss_pct,
       100.0*(clicks-bookings)/clicks AS click_loss_pct,
       100.0*(bookings-drives)/bookings AS booking_loss_pct,
       100.0*drives/bookings AS booking_to_drive_pct, spend_usd/drives AS cpa_usd
FROM levels ORDER BY region;

-- Only the reviewed appointments belong in the no-show denominator.
CREATE TEMP TABLE options AS
SELECT *, 100.0-guardrail_pct AS reviewed_attendance_pct FROM scores WHERE eligible=1;
