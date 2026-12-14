# Cursor | Which developer ads can scale without sacrificing quality?

[ChatGPT for Marketing](../README.md) · Lungelo Sibisi · Scaling recommendation

| **Brand** | Cursor |
|---|---|
| **Project** | Developer Acquisition Strategy |
| **Core skill** | Performance marketing |
| **One-line result** | Both cheapest ads failed the quality check. The alternatives can take $152 (about R2,650). |

## The assignment

[My original brief](../prompts/README.md)

> Cursor: developer acquisition cost per outcome plus video retention, with a scaling recommendation inside guardrails.

ChatGPT analysed the exercise data and prepared the recommendation below.

[**Read the case study**](CASE_STUDY.md) · [Review costs and retention](outputs/review_cost.csv) · [Campaign brief](../data/campaign_briefs/cursor.md)

HackerRank exercise · data as of 21 October 2026 · [`case_30`](../data/sample_marketing_requests.csv)

## Try this prompt

Compare cost per first passing review in each region. Reject ads above the starter-test failure limit even if video retention is strong. Return a capped spend plan and one line of copy to test.

[Files and instructions](../prompts/README.md#cursor) · [Main evidence table](outputs/review_cost.csv) · [ChatGPT’s recommendation](CASE_STUDY.md)

## What the data shows

![Cost of passing reviews and guardrail results by market](outputs/cost.png)

![Reported viewing share at each creative’s last measured second](outputs/retention.png)

## Check the analysis

Run `python 10-cursor-developer-acquisition-strategy/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql), [segment query](../portfolio/video.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../portfolio/README.md).

[Explore all ten marketing exercises](../README.md#project-index)
