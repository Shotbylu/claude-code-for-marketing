-- Run via analysis.py after ../portfolio/base.sql.
-- Preserve the rejected comparison group. A city-only match also finds scope_35.
CREATE TEMP TABLE placement_review AS
SELECT region, scope_id, age_band, eligible, ad_id, delivery_id, reported_outcomes,
       cpa_usd, cost_rank, numerator, denominator, guardrail_pct, reported_decision, scope_cap_usd
FROM scores WHERE region IN ('New York City','Chicago')
ORDER BY region, eligible DESC, cost_rank;
CREATE TEMP VIEW options AS SELECT * FROM scores WHERE region IN ('New York City','Chicago');
