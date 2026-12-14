# Starbucks | Which second of the ad would you move to the front?

[ChatGPT for Marketing](../README.md) · **Creative strategy** · HackerRank exercise · data as of 5 June 2026

> **Test the order-ahead screen first. It drew 36 of 73 clicks in a single second.**

Lungelo Sibisi directed the exercise. ChatGPT performed the analysis and drafted this video edit brief.

## Editing instructions

Make two 10.005-second cuts. Keep the original as the control. For the challenger, open on the phone at 00:03–00:04, keep 00:01–00:03 in place, then play the original first second at 00:03. Leave everything after 00:04 unchanged.

## The moment viewers clicked

**Test the phone shot from 00:03–00:04 as the opening frame.** It shows “Order ahead in the app” and recorded 36 of the 73 call-to-action clicks in Seattle. By the three-second mark, 490 of 1,180 starts had already ended.

## Read the footage against the report

ChatGPT matched case 01, ad 13 and delivery 03 to the [scheduled pickup video](../data/media/starbucks/scheduled-pickup-1094349916323568.mp4). The film opens on a drink and a coffee-break headline, then shows the phone, time selector and download prompt.

| Interval (seconds) | Plays in → out | Retained from start | CTA clicks | Clicks/second |
|---|---:|---:|---:|---:|
| 0–3 | 1,180 → 690 | 58.47% | 14 | 4.67 |
| **3–4** | **690 → 580** | **49.15%** | **36** | **36.00** |
| 4–7.8 | 580 → 431 | 36.53% | 15 | 3.95 |
| 7.8–10.005 | 431 → 375 | 31.78% | 8 | 3.63 |

Only the [four intervals](outputs/moments.csv) were measured. The [second-by-second table](outputs/seconds.csv) labels estimated points using linear viewing loss and evenly spread clicks within each interval. The spike suggests a test. It cannot establish what caused the clicks.

## Test and booking

Randomly split the Seattle audience. Keep length, copy, offer, CTA, placement, audience and arm spend fixed. Switch only if the edit lowers cost per fulfilled first app order and seven-day uninstalls stay at or below 10% after settlement.

In Seattle the video produced 15 orders for USD 90, with 1/30 uninstalls. The text report was pending until 8 June. In Boston the cheaper video cost USD 6 per order but failed at 12%. Text cost USD 9 and passed at 4%. The conditional plan puts USD 110 into Seattle video and USD 55 into Boston text, leaving USD 15.

**Attribution.** Count the first fulfilled order within 48 hours of a new install attributed within 24 hours of a click. Exclude pending reviews. Published numeric reports lack settlement dates, so require dated confirmation before committing spend.

[Charts](README.md) · [Second-by-second viewing notes and estimates](outputs/seconds.csv) · [Source records](outputs/results.csv) · [Spend plan](outputs/plan.csv) · [SQL](queries.sql)

[See the assignment, prompt and charts](README.md) · [Reuse the workflow](../prompts/README.md#starbucks)
