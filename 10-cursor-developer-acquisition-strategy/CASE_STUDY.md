# Cursor | Developer Acquisition Strategy

**Performance marketing** · HackerRank exercise · data as of 21 October 2026

> **In short:** The cheapest ads failed the quality check. I put **USD 152 of USD 188 (about R2,650 of R3,280)** behind the next-best ads and held the rest.

## Which developer acquisition ads can scale?

**Put USD 81 behind ad 137 in the Northeast and USD 71 behind ad 135 on the West Coast.** Both scopes reach their limits. Hold the remaining USD 36 until new capacity opens. Buying the cheapest review in either region would breach the 16% starter-test failure ceiling.

## What counts as acquisition?

In case 30, an eligible developer has to submit a first review after the assigned change passes the starter tests. I divided delivery spend by those reviews, then checked the reviewed failure cohort in each region. Opening the exercise alone earns no credit.

| Region · ad | Spend (USD) | Reviews | USD each | Failed tests | Decision |
|---|---:|---:|---:|---:|---|
| Northeast · 135 | 66 | 17 | 3.88 | 4/21 · 19.05% | Reject |
| Northeast · **137** | 55 | 14 | 3.93 | 1/15 · 6.67% | Scale |
| West Coast · 136 | 53 | 17 | 3.12 | 4/21 · 19.05% | Reject |
| West Coast · **135** | 58 | 16 | 3.63 | 1/17 · 5.88% | Scale |

## What to test next

On the West Coast, ad 136 held 35.87% of starts to 10.260 seconds in the [demo video](../data/media/cursor/demo-first-review-1533986461599660.mp4), ahead of ad 137 at 23.28% over the same window. It still failed the quality check. Ad 135 retained 523/920 plays (56.85%) to 7.132 seconds in the [other video](../data/media/cursor/review-agent-work-faster-1594766782215046.mp4). The [windows](outputs/segments.csv) end before either film finishes.

Test one sentence on the funded Northeast ad, “Run the starter tests before submitting your review.” Keep the video, audience, CTA and arm spend fixed. Switch only if cost per passing submitted review falls and failures stay at or below 16% after settlement.

**Attribution.** Northeast ad 136 and West Coast ad 138 had pending failure reports. Exclude both. Populated reports lack settlement dates, so the split is conditional on the worked-example convention. Require dated confirmation before scaling.

[Charts](README.md) · [Review costs and retention](outputs/review_cost.csv) · [Source records](outputs/results.csv) · [Spend plan](outputs/plan.csv) · [SQL](queries.sql)
