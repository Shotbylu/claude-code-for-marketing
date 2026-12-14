# LinkedIn | Which market got more teams to publish a first campaign?

[ChatGPT for Marketing](../README.md) · **Growth marketing** · HackerRank exercise · data as of 25 August 2026

> **A first publication cost $5.82 (about R102) in Texas and $8.15 (about R142) in New York.**

Lungelo Sibisi directed the exercise. ChatGPT performed the analysis and drafted this onboarding copy test.

## Two versions for New York

**A · Instruction first**  Publish your first sandbox campaign. Practise the steps before you go live.

**B · Benefit first**  Practise the steps before you go live. Publish your first sandbox campaign.

Keep “Try the campaign exercise” on both buttons. Assign eligible teams at random and measure the first verified publication per organisation.

## Why the click leader lost

New York drew 727 more clicks at equal spend, but Texas delivered 36 more first publications. The largest opportunity in New York is helping teams finish their first draft.

## Define activation before comparing costs

The [event inventory](outputs/event_inventory.csv) contains no LinkedIn install event. In case 207, activation is the first verified sandbox campaign published per eligible organisation. ChatGPT followed impressions, clicks, drafts and publications separately for each scope.

| Measure | Texas · 1394 | New York · 1395 |
|---|---:|---:|
| Ad | 131 | 132 |
| Impressions | 38,708 | 59,586 |
| Clicks | 1,106 | 1,833 |
| Drafts | 360 | 432 |
| Verified publications | **126** | **90** |
| Draft to publication | 35.00% | 20.83% |
| Spend (USD) | 733.80 | 733.80 |
| Cost per activated organisation (USD) | **5.82** | **8.15** |
| Reviewed publication failures | 30/360 · 8.33% | 30/432 · 6.94% |

## Spend and next test

The 24 August shared cap of USD 105 replaced USD 128. Put USD 70 into Texas, its current ad ceiling, then USD 35 into New York, below its USD 50 ceiling. Hold USD 15 of the USD 120 brief. A Texas limit effective on 29 August cannot be used early.

The Texas creative mentions moving from draft to published, but the regions, ads and CTAs differ. Once approved, randomise the order of the draft-to-publish instruction and benefit within New York. Keep the words, CTA, placement and spend constant. Switch if cost per first publication falls and the failure rate stays within 10%.

**Attribution and quality.** Both rates passed. The failure metric has its own reviewed numerator. It cannot be inferred by subtracting publications from drafts. Numeric reports lack settlement dates, so this conditional plan uses the worked examples. Require dated confirmation and exclude pending reports.

[Charts](README.md) · [Onboarding by state](outputs/activation.csv) · [Source records](outputs/results.csv) · [Spend plan](outputs/plan.csv) · [SQL](queries.sql)

[See the assignment, prompt and charts](README.md) · [Reuse the workflow](../prompts/README.md#linkedin)
