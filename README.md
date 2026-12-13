# Lungelo Sibisi | Paid media and performance marketing

I plan paid search and social campaigns in South Africa and track which ads bring in leads.<br>
At [Mazda Southern Africa](real-work/CASE_STUDY.md), my Google Ads and local search work generated **210 test-drive enquiries and 140 dealer leads in three months**.<br>
At [Initium Venture Solutions](11-b2b-training-lead-generation/CASE_STUDY.md), I generated **85 B2B leads at R340 per lead** and improved landing-page conversion by **18%**.

[LinkedIn](https://www.linkedin.com/in/lungelo-sibisi-6745aa21b/) · [CV](resources/Lungelo-Sibisi-CV.pdf) · [Portfolio PDF](resources/Lungelo-Sibisi-Portfolio.pdf) · [Watch the 70-second walkthrough](walkthrough/starbucks.mp4) · [Looker Studio dashboard](https://datastudio.google.com/reporting/4ffd2d75-999a-4e48-9619-33cc135b4428/page/tEnnC)

## Which shot should open the Starbucks ad?

**Test the order-ahead screen first.** In this exercise, 490 of 1,180 playbacks ended in the first three seconds. The next second accounted for 36 of 73 recorded clicks. I would test the new opening against the original and compare cost per fulfilled order while keeping seven-day uninstalls at or below 10%.

![The one-second order-ahead shot drew 36 clicks. The three-second opening drew 14.](04-starbucks-video-creative-performance-analysis/outputs/clicks.png)

[Read the Starbucks case](04-starbucks-video-creative-performance-analysis/CASE_STUDY.md) · [Video transcript](walkthrough/transcript.md)

[View the dashboard results without signing in](dashboard/README.md) · In Looker Studio, filter by Starbucks and select **fails** to see why the cheaper Boston video missed the quality check.

## Two more decisions

- [Target](02-target-apple-product-profitability-analysis/CASE_STUDY.md) · **AirPods earned $480 (about R8,380) more after ad costs** in one comparison, even though the Watch ad cost less per sale.
- [Fanout](09-fanout-marketing-attribution-and-reporting-audit/CASE_STUDY.md) · **Removing double counting changed the winning ad.** The corrected report showed 120 first cross-posts instead of 212.

I use GA4 and Looker Studio for reporting, and SQL and Python to check the numbers. The first ten studies use HackerRank exercise data. They describe scenarios involving real brands. The training and Mazda results come from my own work. Dollar figures are USD. Approximate rand amounts use a fixed illustration of R17.46 per dollar.

## Project index

Open a project for its charts, SQL and results. The last column goes straight to the one-page decision.

| # | Brand | Project | Core skill | Case study |
|---|---|---|---|---|
| 01 | Ramp | [B2B Demo Conversion Optimisation](01-ramp-b2b-demo-conversion-optimisation/) | A/B testing | [Read](01-ramp-b2b-demo-conversion-optimisation/CASE_STUDY.md) |
| 02 | Target | [Apple Product Profitability Analysis](02-target-apple-product-profitability-analysis/) | Commercial analytics | [Read](02-target-apple-product-profitability-analysis/CASE_STUDY.md) |
| 03 | Samsung | [Galaxy Fold8 Customer Acquisition](03-samsung-galaxy-fold8-customer-acquisition/) | Paid media optimisation | [Read](03-samsung-galaxy-fold8-customer-acquisition/CASE_STUDY.md) |
| 04 | Starbucks | [Video Creative Performance Analysis](04-starbucks-video-creative-performance-analysis/) | Creative strategy | [Read](04-starbucks-video-creative-performance-analysis/CASE_STUDY.md) |
| 05 | IKEA | [Multi-Market Campaign Planning](05-ikea-multi-market-campaign-planning/) | Budget allocation | [Read](05-ikea-multi-market-campaign-planning/CASE_STUDY.md) |
| 06 | NVIDIA | [B2B Lead Generation Audit](06-nvidia-b2b-lead-generation-audit/) | Conversion tracking | [Read](06-nvidia-b2b-lead-generation-audit/CASE_STUDY.md) |
| 07 | Renault | [Automotive Lead-to-Test-Drive Analysis](07-renault-automotive-lead-to-test-drive-analysis/) | Funnel optimisation | [Read](07-renault-automotive-lead-to-test-drive-analysis/CASE_STUDY.md) |
| 08 | LinkedIn | [User Onboarding Campaign Analysis](08-linkedin-user-onboarding-campaign-analysis/) | Growth marketing | [Read](08-linkedin-user-onboarding-campaign-analysis/CASE_STUDY.md) |
| 09 | Fanout | [Marketing Attribution and Reporting Audit](09-fanout-marketing-attribution-and-reporting-audit/) | Data reconciliation | [Read](09-fanout-marketing-attribution-and-reporting-audit/CASE_STUDY.md) |
| 10 | Cursor | [Developer Acquisition Strategy](10-cursor-developer-acquisition-strategy/) | Performance marketing | [Read](10-cursor-developer-acquisition-strategy/CASE_STUDY.md) |
| 11 | Training provider (client work) | [B2B Training Lead Generation](11-b2b-training-lead-generation/) | Paid social and conversion optimisation | [Read](11-b2b-training-lead-generation/CASE_STUDY.md) |

## Data and method

The exercise studies draw on eight SQLite databases, 30 [campaign briefs](data/campaign_briefs/) and 14 independent requests, each with its own cutoff, success event and budget. I count only the qualifying outcome, use the latest version of each report, check quality limits before ranking on cost and stop when the authorised budget runs out.

[How I treated settlement dates and missing evidence](portfolio/README.md) · [Shared SQL](portfolio/base.sql)

## How to run

With [uv](https://github.com/astral-sh/uv) installed, run this command from the repository root.

```powershell
uv run --no-project --python 3.12 --with-requirements requirements.txt python run_all.py
```

Alternatively, use Python 3.11 or newer in a virtual environment. The analyses run offline once the two dependencies are installed. From the repository root in PowerShell, run

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe run_all.py
```

With an active Python environment, run `python run_all.py` on any platform. To rebuild one case, run `python 01-ramp-b2b-demo-conversion-optimisation/analysis.py`. Use `python verify.py` to check the existing outputs without regenerating charts.

The scripts open the databases read-only and write to the individual project output folders. The verification step checks source values, pending results, budgets, local links and all six selected worked allocations. No live platform access or account credentials are needed.
