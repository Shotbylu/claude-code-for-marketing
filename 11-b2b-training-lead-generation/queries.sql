-- Source: one summary row of figures from the owner's CV and campaign records.
-- The first four columns are reported figures. No lead-level data is included.
SELECT
    leads,
    months,
    cpl_zar,
    conversion_lift_pct,
    -- A period average does not tell us how lead volume varied by month.
    ROUND(1.0 * leads / NULLIF(months, 0), 2) AS mean_leads_per_month,
    -- Indicative only: the reported cost per lead may have been rounded.
    ROUND(leads * cpl_zar, 2) AS implied_spend_zar,
    -- Relative change on a base of 100. Neither column is a conversion rate.
    100 AS conversion_index_before,
    ROUND(100 * (1 + conversion_lift_pct / 100.0), 2) AS conversion_index_after
FROM campaign;
