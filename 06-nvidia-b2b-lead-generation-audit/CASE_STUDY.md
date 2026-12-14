# NVIDIA | When does zero mean the campaign failed?

[ChatGPT for Marketing](../README.md) · **Conversion tracking** · HackerRank exercise · data as of 19 August 2026

> **One zero followed a completed review. The other still had four days left to run.**

Lungelo Sibisi directed the exercise. ChatGPT performed the analysis and drafted this tracking audit.

## Dashboard labels

Use “0 qualifying guide deliveries • review complete” for the reviewed count and “Awaiting review • due 23 August” for the open one. Leave both cost fields blank. A zero denominator and a missing denominator need different explanations.

## What the two reports actually say

**One zero survived reconciliation. The other was a placeholder.** Both dashboards displayed zero for ad 46 on 19 August. Only case 55 had a completed review. Pausing both campaigns on that display alone would treat an open measurement window as a failed launch.

## Follow the event trail

ChatGPT matched each Northeast delivery to its form submissions, any dashboard display, the signed download event and the separate guide delivery failure report. A qualifying download is the first confirmed guide delivery following an eligible attributed click.

| Case · ad | Forms | Reported downloads | Spend (USD) | USD per download | Delivery failures |
|---|---:|---:|---:|---:|---:|
| 55 · 46 | 725 | 0 final | 266.90 | Undefined | 40/725 · 5.52% |
| 55 · 47 | 565 | 60 | 316.95 | 5.28 | 30/565 · 5.31% |
| 260 · 46 | 290 | Pending | 160.35 | Unknown | 16/290 · 5.52% |
| 260 · 47 | 226 | 36 | 190.41 | 5.29 | 12/226 · 5.31% |

In case 55, review `outcome-report_1660` was due on 18 August. The next day `outcome-report_1661` explicitly recorded a reconciled zero. In case 260, `outcome-report_2082` remained open until 23 August, after the 22 August deadline. Later reports have no part in this decision.

## What to fix

Reconcile eligible click, form and guide delivery IDs before blaming creative. Aggregate reports cannot identify which forms failed qualification or whether tracking dropped a confirmation. Show “pending” until the signed result arrives. For case 55 alone, prepare a guide-preview headline test after verifying the tracking and settlement. Leave the case 260 test on hold.

**Attribution and quality.** All four failure rates clear 8%, which says little about qualification. In each separate USD 120 request, ad 47 has a USD 60 ceiling. Hold the other USD 60 under the worked-example convention. All numeric rows, including the final zero, lack their own settlement date. Strict confirmation therefore remains unavailable.

[Charts](README.md) · [Review trail](outputs/audit.csv) · [Source records](outputs/results.csv) · [Spend plan](outputs/plan.csv) · [SQL](queries.sql)

[See the assignment, prompt and charts](README.md) · [Reuse the workflow](../prompts/README.md#nvidia)
