# Samsung | Can the same Fold8 video work in two states?

[ChatGPT for Marketing](../README.md) · Lungelo Sibisi · Regional media plan

| **Brand** | Samsung |
|---|---|
| **Project** | Galaxy Fold8 Customer Acquisition |
| **Core skill** | Paid media optimisation |
| **One-line result** | The group chat ad cleared the 8% return limit in both states. Each cheaper alternative reached 19.05%. |

## The assignment

[My original brief](../prompts/README.md)

> Samsung: full acquisition read for Fold8 - cost per outcome by scope, guardrail check, plus video retention using video_segment_metrics.

ChatGPT analysed the exercise data and prepared the recommendation below.

[**Read the case study**](CASE_STUDY.md) · [Acquisition by market](outputs/acquisition.csv) · [Campaign brief](../data/campaign_briefs/samsung.md)

HackerRank exercise · data as of 21 March 2026 · [`case_10`](../data/sample_marketing_requests.csv)

## Try this prompt

Rank switcher ads in California and Texas by cost per retained order. Check local return rates, then compare video retention at matching timestamps. Show how much each state can take.

[Files and instructions](../prompts/README.md#samsung) · [Main evidence table](outputs/acquisition.csv) · [ChatGPT’s recommendation](CASE_STUDY.md)

## What the data shows

![Retained Fold8 order costs and status in California and Texas](outputs/cost.png)

![Share still watching at the last measured boundary for each ad](outputs/retention.png)

## Check the analysis

Run `python 03-samsung-galaxy-fold8-customer-acquisition/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql), [segment query](../portfolio/video.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../portfolio/README.md).

[Explore all ten marketing exercises](../README.md#project-index)
