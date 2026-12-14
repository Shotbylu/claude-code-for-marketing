# Ramp | Which opening line got more buyers to attend a demo?

[ChatGPT for Marketing](../README.md) · Lungelo Sibisi · Rollout brief

| **Brand** | Ramp |
|---|---|
| **Project** | B2B Demo Conversion Optimisation |
| **Core skill** | A/B testing |
| **One-line result** | The new opener cut cost per attended demo by 56%, even though bookings fell. |

## The assignment

[My original brief](../prompts/README.md)

> Ramp: read the completed A/B tests, state what changed, what was held fixed, the result, and a ship/kill call.

ChatGPT analysed the exercise data and prepared the recommendation below.

[**Read the case study**](CASE_STUDY.md) · [Comparison records](outputs/arms.csv) · [Campaign brief](../data/campaign_briefs/ramp.md)

HackerRank exercise · data as of 16 January 2026 · [`case_48`](../data/marketing_requests.csv) · [`case_250`](../data/marketing_requests.csv)

## Try this prompt

Compare the randomised LinkedIn ads for Northeast finance leads. Show bookings, attended demos, cost per attended demo and no-shows. Identify which test isolates the opening line. Tell the copywriter exactly what to keep.

[Files and instructions](../prompts/README.md#ramp) · [Main evidence table](outputs/arms.csv) · [ChatGPT’s recommendation](CASE_STUDY.md)

## What the data shows

![Reported cost per attended qualified demo for four randomised arms](outputs/cost.png)

![Reviewed no-shows in each arm against the 20% ceiling](outputs/quality.png)

## Check the analysis

Run `python 01-ramp-b2b-demo-conversion-optimisation/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../portfolio/README.md).

[Explore all ten marketing exercises](../README.md#project-index)
