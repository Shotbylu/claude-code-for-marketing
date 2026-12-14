# IKEA | Which Chicago audience is actually approved?

[ChatGPT for Marketing](../README.md) · **Budget allocation** · HackerRank exercise · data as of 17 January 2026

> **Plan $77 (about R1,340) per approved market and hold $17 (about R300).**

Lungelo Sibisi directed the exercise. ChatGPT performed the analysis and drafted this budget split.

## Approval sheet

Show the city, age band and approval status together. Mark the Chicago 18–24 row “Excluded” even though it appears under the right city. Lock the proposed amount at zero for excluded rows and check the total against the brief.

## Why would a Chicago-only filter waste budget?

**Reserve USD 77 for New York City and USD 77 for Chicago. Leave USD 17 unallocated.** Both approved scopes are full at that point. The biggest Chicago number came from a different audience.

## Trace the copied result

In case 02, the 30 requests on the approval sheet trace to `delivery_20`, ad 03 in `scope_35`. That Chicago audience is labelled 18–24 and explicitly ineligible. Its 7 rejections from 37 reviews also exceeded the 8% ceiling. The approved Chicago audience is `scope_40`, labelled 18+. The eligibility flag decides the booking even where ages overlap.

ChatGPT counted one eligible kit request per fulfilment confirmation, compared spend per request, then checked the reviewed rejection rate before allocating the USD 171 budget.

| Approved placement | Ad | Spend (USD) | Requests | USD each | Rejections | Plan (USD) |
|---|---|---:|---:|---:|---:|---:|
| New York · 54 | 05 | 52 | 19 | 2.74 | 1/20 · 5% | **77** |
| Chicago · 40 | 05 | 72 | 20 | 3.60 | 5/25 · 20% | 0 |
| Chicago · 40 | 04 | 75 | 19 | 3.95 | 1/20 · 5% | **77** |

## Make the approval sheet safer

Give each row a request ID, scope ID and ad ID. Display the market, age band and eligibility beside them. Block rows marked ineligible before sorting by cost. That prevents a reviewer from selecting a cheaper placement in the wrong group.

**Attribution and limits.** The plan uses the worked examples’ treatment of published numeric reports. Those rows lack explicit settlement dates, so the strict view holds the budget. Reviews due 18 January for New York ad 04 and Chicago ad 02 were pending and cannot affect the 17 January decision. No additional ad ceilings applied to the two selected rows.

[Charts](README.md) · [Audience and eligibility checks](outputs/placement_review.csv) · [Source records](outputs/results.csv) · [Spend plan](outputs/plan.csv) · [SQL](queries.sql)

[See the assignment, prompt and charts](README.md) · [Reuse the workflow](../prompts/README.md#ikea)
