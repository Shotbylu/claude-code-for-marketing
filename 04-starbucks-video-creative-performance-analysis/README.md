# 04  /  Starbucks

| **Brand** | Starbucks |
|---|---|
| **Project** | Video Creative Performance Analysis |
| **Core skill** | Creative strategy |
| **One-line result** | Test the order-ahead shot first. It drew 36 of 73 clicks in one second. |

[**Read the case study**](CASE_STUDY.md) · [Second-by-second viewing notes and estimates](outputs/seconds.csv) · [Campaign brief](../data/campaign_briefs/starbucks.md)

HackerRank exercise · data as of 5 June 2026 · [`case_01`](../data/sample_marketing_requests.csv)

![Seattle pickup video retention at observed time boundaries](outputs/retention.png)

![Call-to-action clicks by measured video interval](outputs/clicks.png)

[Watch the 70-second walkthrough](../walkthrough/starbucks.mp4) · [Read the transcript](../walkthrough/transcript.md)

## Reproduce the decision

Run `python 04-starbucks-video-creative-performance-analysis/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql), [segment query](../portfolio/video.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../README.md#data-and-method).

[Back to all ten projects](../README.md#project-index)
