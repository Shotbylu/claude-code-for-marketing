# LinkedIn | Which market got more teams to publish a first campaign?

[ChatGPT for Marketing](../README.md) · Lungelo Sibisi · Onboarding copy test

| **Brand** | LinkedIn |
|---|---|
| **Project** | User Onboarding Campaign Analysis |
| **Core skill** | Growth marketing |
| **One-line result** | A first publication cost $5.82 (about R102) in Texas and $8.15 (about R142) in New York. |

## The assignment

[My original brief](../prompts/README.md)

> LinkedIn: onboarding/install funnel, cost per activated user by scope.

ChatGPT analysed the exercise data and prepared the recommendation below.

[**Read the case study**](CASE_STUDY.md) · [Onboarding by state](outputs/activation.csv) · [Campaign brief](../data/campaign_briefs/linkedin.md)

HackerRank exercise · data as of 25 August 2026 · [`case_207`](../data/marketing_requests.csv)

## Try this prompt

Check whether the data records an install. Define activation from the available events, compare Texas with New York at equal spend and propose a copy test for the weakest step. Apply the latest effective shared cap.

[Files and instructions](../prompts/README.md#linkedin) · [Main evidence table](outputs/activation.csv) · [ChatGPT’s recommendation](CASE_STUDY.md)

## What the data shows

![Share of drafts reaching verified publication in each state](outputs/activation.png)

![Media cost per activated organisation](outputs/cost.png)

## Check the analysis

Run `python 08-linkedin-user-onboarding-campaign-analysis/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../portfolio/README.md).

[Explore all ten marketing exercises](../README.md#project-index)
