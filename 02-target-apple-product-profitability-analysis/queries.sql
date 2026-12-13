-- Run via analysis.py after ../portfolio/base.sql.
-- The net event already deducts cancelled and returned units. Do not deduct twice.
-- Both signed requests use two-digit whole USD amounts. Normalise the two
-- phrasings before extraction. Python checks the result against the actual text.
CREATE TEMP TABLE economics AS
WITH signed AS (
    SELECT case_id, replace(question, ' per qualifying unit for ', ' for ') AS wording
    FROM requests WHERE objective='net_value'
), terms AS (
    SELECT s.*, CASE WHEN s.objective='net_value' THEN
        CAST(substr(q.wording, instr(q.wording,' for '||s.ad_id)-2, 2) AS INTEGER)
        END AS per_unit_usd
    FROM scores s LEFT JOIN signed q USING (case_id)
), amounts AS (
    SELECT *, per_unit_usd*reported_outcomes-spend_usd AS contribution_usd
    FROM terms
)
SELECT *, CASE WHEN contribution_usd IS NOT NULL THEN
    RANK() OVER (PARTITION BY scope_id ORDER BY contribution_usd DESC) END AS contribution_rank,
    CAST(secondary_limit_pct*denominator/100 AS INTEGER) AS late_orders_allowed
FROM amounts ORDER BY case_id, scope_id, cost_rank;

-- Signed contribution is the decision metric where available. In case 03
-- maximise eligible net units at equal historical spend.
CREATE TEMP VIEW options AS
SELECT *, COALESCE(contribution_usd,reported_outcomes) AS objective_value FROM economics;
