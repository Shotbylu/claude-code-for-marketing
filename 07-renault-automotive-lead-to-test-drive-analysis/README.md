# Renault | Where do fleet buyers drop out before a test drive?

[ChatGPT for Marketing](../README.md) · Lungelo Sibisi · Ad and dealer copy

| **Brand** | Renault |
|---|---|
| **Project** | Automotive Lead-to-Test-Drive Analysis |
| **Core skill** | Funnel optimisation |
| **One-line result** | Of 46,376 impressions, 962 led to clicks and 89 to qualifying drives. Test a more specific headline. |

## The assignment

[My original brief](../prompts/README.md)

> Renault: funnel from impression to click to test-drive outcome, find the biggest drop-off stage and a fix.

ChatGPT analysed the exercise data and prepared the recommendation below.

[**Read the case study**](CASE_STUDY.md) · [Regional and combined funnels](outputs/funnel.csv) · [Campaign brief](../data/campaign_briefs/renault.md)

HackerRank exercise · data as of 13 April 2026 · [`case_18`](../data/sample_marketing_requests.csv)

## Try this prompt

Build the funnel by dealer market from impression to eligible attendance. Identify the biggest relative loss and a second problem a dealer could act on. Draft a headline and an appointment reminder.

[Files and instructions](../prompts/README.md#renault) · [Main evidence table](outputs/funnel.csv) · [ChatGPT’s recommendation](CASE_STUDY.md)

## What the data shows

![Loss between each pair of funnel stages](outputs/loss.png)

![Reported cost per attended drive and dealer no-show decisions](outputs/cost.png)

## Check the analysis

Run `python 07-renault-automotive-lead-to-test-drive-analysis/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../portfolio/README.md).

[Explore all ten marketing exercises](../README.md#project-index)
