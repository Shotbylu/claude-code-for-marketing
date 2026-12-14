# Starbucks | Which second of the ad would you move to the front?

[ChatGPT for Marketing](../README.md) · Lungelo Sibisi · Video edit brief

| **Brand** | Starbucks |
|---|---|
| **Project** | Video Creative Performance Analysis |
| **Core skill** | Creative strategy |
| **One-line result** | Test the order-ahead screen first. It drew 36 of 73 clicks in a single second. |

## The assignment

[My original brief](../prompts/README.md)

> Starbucks: second-by-second video retention and CTA-click analysis, tie to the real video files, recommend an opening-shot change with a timestamp.

ChatGPT analysed the exercise data and prepared the recommendation below.

[**Read the case study**](CASE_STUDY.md) · [Second-by-second viewing notes and estimates](outputs/seconds.csv) · [Campaign brief](../data/campaign_briefs/starbucks.md) · [Measured intervals](outputs/moments.csv)

HackerRank exercise · data as of 5 June 2026 · [`case_01`](../data/sample_marketing_requests.csv)

## Try this prompt

Match the Seattle video to its measured intervals. Find where viewers left and where they clicked. Give the editor a precise opening cut, identify the metric that would justify keeping it and check whether Boston should use the same ad.

[Files and instructions](../prompts/README.md#starbucks) · [Main evidence table](outputs/moments.csv) · [ChatGPT’s recommendation](CASE_STUDY.md)

## What the data shows

![Seattle pickup video retention at observed time boundaries](outputs/retention.png)

![Call-to-action clicks by measured video interval](outputs/clicks.png)

[Watch the 70-second walkthrough](../walkthrough/starbucks.mp4) · [Read the transcript](../walkthrough/transcript.md)

## Check the analysis

Run `python 04-starbucks-video-creative-performance-analysis/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql), [segment query](../portfolio/video.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../portfolio/README.md).

[Explore all ten marketing exercises](../README.md#project-index)
