# Fanout | Did the winning ad survive a reporting audit?

[ChatGPT for Marketing](../README.md) · Lungelo Sibisi · Corrected performance report

| **Brand** | Fanout |
|---|---|
| **Project** | Marketing Attribution and Reporting Audit |
| **Core skill** | Data reconciliation |
| **One-line result** | The count fell from 212 to 120 first cross-posts. A different ad came out ahead on cost. |

## The assignment

[My original brief](../prompts/README.md)

> Fanout: reconcile delivery, outcome, and secondary reports, surface mismatches and double-counting, define a clean reporting method.

ChatGPT analysed the exercise data and prepared the recommendation below.

[**Read the case study**](CASE_STUDY.md) · [Reconciliation by delivery](outputs/reconciliation.csv) · [Campaign brief](../data/campaign_briefs/fanout.md)

HackerRank exercise · data as of 9 April 2026 · [`case_135`](../data/marketing_requests.csv)

## Try this prompt

Rebuild first cross-posts using the latest report available per delivery. Compare the result with adding every report. Show the impact on spend and ranking, then draft a correction for stakeholders.

[Files and instructions](../prompts/README.md#fanout) · [Main evidence table](outputs/reconciliation.csv) · [ChatGPT’s recommendation](CASE_STUDY.md)

## What the data shows

![First cross-posts before and after removing superseded reports](outputs/outcomes.png)

![Spend repeated by a raw join compared with unique delivery spend](outputs/spend.png)

## Check the analysis

Run `python 09-fanout-marketing-attribution-and-reporting-audit/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../portfolio/README.md).

[Explore all ten marketing exercises](../README.md#project-index)
