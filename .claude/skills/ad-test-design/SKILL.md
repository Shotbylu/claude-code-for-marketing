---
name: ad-test-design
description: Design an A/B test for an ad, creative or audience. Sets one variable, a success metric, a guardrail metric, a stop rule and a sample-size check. Use when a study ends with "test this" or the owner asks how to test a change.
---

# Ad test design

A test answers one question. Timing patterns in past data only suggest what to test.

## Steps

1. **Question.** One sentence: "Does <change> lower <metric> for <audience>?"
2. **One variable.** Change one thing only (opening shot, headline, offer, audience). Keep length, copy, offer, CTA, placement, audience, budget and schedule the same across arms. List what is held fixed.
3. **Split.** Random split of the same audience. Never compare two time periods or two audiences as if they were arms.
4. **Success metric.** One metric, defined by event and window (for example, cost per first fulfilled order within 48 hours of an attributed install). Say how it is counted and which report settles it.
5. **Guardrail metric.** One quality metric with a limit and operator (for example, seven-day uninstall rate at or below 10%). A cheaper arm that fails the guardrail loses.
6. **Sample check.** Estimate the baseline rate, the smallest change worth acting on, and the events per arm needed (a standard two-proportion sample-size calculation, 80% power, 5% significance). Compare with the budget and the cost per event. If the budget cannot buy that many events, say the test cannot decide and either raise the effect size worth testing or run longer.
7. **Stop rule.** Write it before launch: minimum run length (at least one full week for weekday effects), the event count that ends the test, and no early stop on a good-looking day. Stop early only if the guardrail breaks badly.
8. **Pending data.** Wait for settlement dates before reading results. Pending is not a result.
9. **Decision table.** Write what you will do if the success metric wins and the guardrail passes, wins and fails, loses, or is inconclusive.

## Output

A one-page plan with the nine items above filled in, and a line for what the test cannot
show (for example, effects beyond the test window or other audiences). Do not state a
predicted lift as fact.
