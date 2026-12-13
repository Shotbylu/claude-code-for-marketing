-- Run via analysis.py after ../portfolio/base.sql.
-- Link each randomised arm to its own spend, attendance and reviewed no-shows.
CREATE TEMP TABLE arms AS
SELECT t.comparison_id, t.arm_id, t.assignment_method, t.changed_element, t.held_fixed,
       s.case_id, s.scope_id, s.ad_id, s.delivery_id, s.ad_copy, s.cta,
       s.spend_usd, s.funnel_count AS bookings, s.reported_outcomes AS demos,
       s.cpa_usd, s.numerator, s.denominator, s.guardrail_pct, s.passes,
       100*(1 - s.cpa_usd / FIRST_VALUE(s.cpa_usd) OVER
           (PARTITION BY t.comparison_id ORDER BY arm_id)) AS cost_reduction_pct
FROM scores s JOIN ab_tests t USING (delivery_id)
WHERE s.eligible=1 AND t.reported_on<=s.as_of
ORDER BY length(t.comparison_id), t.comparison_id, arm_id;

-- Only tested deliveries qualify for this comparison.
CREATE TEMP VIEW options AS SELECT s.* FROM scores s JOIN arms a USING (delivery_id);
