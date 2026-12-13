# 06  /  NVIDIA

| **Brand** | NVIDIA |
|---|---|
| **Project** | B2B Lead Generation Audit |
| **Core skill** | Conversion tracking |
| **One-line result** | Two dashboard zeros masked different states. One review had returned a final zero and the other was still open. |

[**Read the case study**](CASE_STUDY.md) · [Review trail](outputs/audit.csv) · [Campaign brief](../data/campaign_briefs/nvidia.md)

HackerRank exercise · data as of 19 August 2026 · [`case_55`](../data/marketing_requests.csv) · [`case_260`](../data/marketing_requests.csv)

![Final review versus pending downloads across the two briefs](outputs/downloads.png)

![Form submissions before checking guide delivery](outputs/forms.png)

## Reproduce the decision

Run `python 06-nvidia-b2b-lead-generation-audit/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../README.md#data-and-method).

[Back to all ten projects](../README.md#project-index)
