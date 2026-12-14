# Ramp | Which opening line got more buyers to attend a demo?

[ChatGPT for Marketing](../README.md) · **A/B testing** · HackerRank exercise · data as of 16 January 2026

> **The new opener cut cost per attended demo by 56%, even though bookings fell.**

Lungelo Sibisi directed the exercise. ChatGPT performed the analysis and drafted this rollout brief.

## Copy brief

Keep “See which team owns a charge before your next AI-spend review.” above the existing body copy and keep “Learn More”. For the next test, hold that opener fixed and change only the button to “See Details”.

## What the controlled test isolated

For Northeast finance leads, keep the new opening once the reports are confirmed. The controlled test generated 100 attended demos against 44 at the same spend. A second comparison changed the button as well, so it cannot tell us whether a new button helped.

## What changed

Both tests randomly split the eligible LinkedIn feed audience. Within each comparison the dates, placement, asset, offer, original body copy and spend were fixed. ChatGPT counted one attended Token Spend Management demo per qualifying company. A booking alone earned no credit.

| Test and ad | Change | Spend (USD) | Attended | USD per demo | Reviewed no-shows |
|---|---|---:|---:|---:|---:|
| 48 · 54 | Control | 342.36 | 44 | 7.78 | 33/176 · 18.75% |
| 48 · 160 | Opener | 342.36 | 100 | 3.42 | 24/125 · 19.20% |
| 250 · 54 | Control | 291.06 | 33 | 8.82 | 39/208 · 18.75% |
| 250 · 161 | Opener and button | 291.06 | 75 | 3.88 | 21/110 · 19.09% |

In `ab-test_48` the line “See which team owns a charge before your next AI-spend review.” came before the existing copy. Both arms kept “Learn More”. The treatment generated fewer bookings (145 versus 186) but **56% lower cost per attended demo**. Optimising to bookings would have picked the wrong ad.

## Rollout decision

In `ab-test_250` the treatment also replaced “Learn More” with “See Details”. Keep that combination for its own brief and test the button separately before rolling it out. The West Coast scopes were ineligible. The two USD 130 requests are independent.

**Attribution and quality.** All four reviewed no-show rates cleared the 20% maximum. The winning opener was only 0.80 percentage points inside it. Numeric reports have no settlement date, so these are conditional findings under the worked examples. Require dated confirmation before spending and exclude pending reviews.

[Charts](README.md) · [Comparison records](outputs/arms.csv) · [Source records](outputs/results.csv) · [Spend plan](outputs/plan.csv) · [SQL](queries.sql)

[See the assignment, prompt and charts](README.md) · [Reuse the workflow](../prompts/README.md#ramp)
