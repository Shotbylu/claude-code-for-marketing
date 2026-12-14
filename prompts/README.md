# How I briefed ChatGPT for marketing

[Lungelo Sibisi](../README.md) · [Analysis rules](../portfolio/README.md) · [Dashboard](../dashboard/README.md)

I supplied the dataset, named the ten projects and defined what each decision had to respect. Here are two excerpts from my original instructions.

> Build a single GitHub-ready repository containing 10 paid-media / performance marketing portfolio projects, each based on a real brand in the local "Marketing Dataset".

> Every number in a case study must trace to a query. No invented figures.

Each exercise folder includes its original assignment. The prompts below are shorter versions written for reuse. They are not chat transcripts. The final prompt uses my later client example.

## Try one in five minutes

1. Open the [Starbucks folder](../04-starbucks-video-creative-performance-analysis/). Download `moments.csv` and `results.csv` from its outputs. Add the [source video](../data/media/starbucks/scheduled-pickup-1094349916323568.mp4) to check what appears on screen.
2. Give ChatGPT those files and the [Starbucks prompt](#starbucks). Ask for a cut list, the calculation and one reason the proposed change could fail.
3. Check the answer against the [measured intervals](../04-starbucks-video-creative-performance-analysis/outputs/moments.csv). The four rows record 14, 36, 15 and 8 clicks. The phone shot received 36 ÷ 73, or 49.3%. The report cannot tell us whether moving it would improve orders.
4. Compare the output with the [finished brief](../04-starbucks-video-creative-performance-analysis/CASE_STUDY.md). The key test is whether cost per fulfilled first order falls while seven-day uninstalls stay within 10%.

## Rebuild from source

For a fresh analysis, give a coding agent access to this repository, including the campaign brief, request and SQLite files. For a quick review, attach the linked table, the project’s `outputs/results.csv` and any additional files named below. The tables are already processed. To test the full workflow independently, start from the source files and withhold the finished outputs.

Use this instruction before the ten exercise prompts. For the training example, use the single campaign summary and its own prompt.

> Work only from the files provided. Identify the campaign’s success event, reporting cutoff and quality limit. Write and run SQL and Python to calculate the result. Keep one current report per delivery and event. Show exclusions, report dates and the calculation behind the recommendation. Separate undated figures from confirmed results. Respect all audience and budget limits. Return a short decision, a useful marketing deliverable and a table I can check. Flag missing evidence and leave unverified spend on hold.

For a video review, supply the footage and the segment data. For work with client information, use approved anonymised aggregates. Remove customer and account details first.

## Prompts by assignment

### Ramp

**Rollout brief** · [Input table](../01-ramp-b2b-demo-conversion-optimisation/outputs/arms.csv) · [See the output](../01-ramp-b2b-demo-conversion-optimisation/CASE_STUDY.md)

[Brief and source files](../01-ramp-b2b-demo-conversion-optimisation/) · [Delivery records](../01-ramp-b2b-demo-conversion-optimisation/outputs/results.csv)

> Compare the randomised LinkedIn ads for Northeast finance leads. Show bookings, attended demos, cost per attended demo and no-shows. Identify which test isolates the opening line. Tell the copywriter exactly what to keep.

### Target

**Product selection** · [Input table](../02-target-apple-product-profitability-analysis/outputs/economics.csv) · [See the output](../02-target-apple-product-profitability-analysis/CASE_STUDY.md)

[Brief and source files](../02-target-apple-product-profitability-analysis/) · [Delivery records](../02-target-apple-product-profitability-analysis/outputs/results.csv)

> Compare Apple Watch and AirPods within each placement. Use the margin in that request, account for returns exactly once and show which product wins on contribution. What can you decide if the margin is missing?

### Samsung

**Regional media plan** · [Input table](../03-samsung-galaxy-fold8-customer-acquisition/outputs/acquisition.csv) · [See the output](../03-samsung-galaxy-fold8-customer-acquisition/CASE_STUDY.md)

[Brief and source files](../03-samsung-galaxy-fold8-customer-acquisition/) · [Delivery records](../03-samsung-galaxy-fold8-customer-acquisition/outputs/results.csv) · [Segments](../03-samsung-galaxy-fold8-customer-acquisition/outputs/segments.csv)

> Rank switcher ads in California and Texas by cost per retained order. Check local return rates, then compare video retention at matching timestamps. Show how much each state can take.

### Starbucks

**Video edit brief** · [Input table](../04-starbucks-video-creative-performance-analysis/outputs/moments.csv) · [See the output](../04-starbucks-video-creative-performance-analysis/CASE_STUDY.md)

[Brief and source files](../04-starbucks-video-creative-performance-analysis/) · [Delivery records](../04-starbucks-video-creative-performance-analysis/outputs/results.csv)

> Match the Seattle video to its measured intervals. Find where viewers left and where they clicked. Give the editor a precise opening cut, identify the metric that would justify keeping it and check whether Boston should use the same ad.

### IKEA

**Budget split** · [Input table](../05-ikea-multi-market-campaign-planning/outputs/placement_review.csv) · [See the output](../05-ikea-multi-market-campaign-planning/CASE_STUDY.md)

[Brief and source files](../05-ikea-multi-market-campaign-planning/) · [Delivery records](../05-ikea-multi-market-campaign-planning/outputs/results.csv)

> Trace the 30 kit requests on the approval sheet to their delivery and audience. Check eligibility, rejection rates and capacity before splitting the $171 budget between Chicago and New York. Account for every dollar.

### NVIDIA

**Tracking audit** · [Input table](../06-nvidia-b2b-lead-generation-audit/outputs/audit.csv) · [See the output](../06-nvidia-b2b-lead-generation-audit/CASE_STUDY.md)

[Brief and source files](../06-nvidia-b2b-lead-generation-audit/) · [Delivery records](../06-nvidia-b2b-lead-generation-audit/outputs/results.csv)

> Compare the two zeroes on the guide download dashboard using only evidence available on 19 August. Trace each from form submission to reviewed delivery. Write the status a campaign manager should see for each.

### Renault

**Ad and dealer copy** · [Input table](../07-renault-automotive-lead-to-test-drive-analysis/outputs/funnel.csv) · [See the output](../07-renault-automotive-lead-to-test-drive-analysis/CASE_STUDY.md)

[Brief and source files](../07-renault-automotive-lead-to-test-drive-analysis/) · [Delivery records](../07-renault-automotive-lead-to-test-drive-analysis/outputs/results.csv)

> Build the funnel by dealer market from impression to eligible attendance. Identify the biggest relative loss and a second problem a dealer could act on. Draft a headline and an appointment reminder.

### LinkedIn

**Onboarding copy test** · [Input table](../08-linkedin-user-onboarding-campaign-analysis/outputs/activation.csv) · [See the output](../08-linkedin-user-onboarding-campaign-analysis/CASE_STUDY.md)

[Brief and source files](../08-linkedin-user-onboarding-campaign-analysis/) · [Delivery records](../08-linkedin-user-onboarding-campaign-analysis/outputs/results.csv) · [Event inventory](../08-linkedin-user-onboarding-campaign-analysis/outputs/event_inventory.csv)

> Check whether the data records an install. Define activation from the available events, compare Texas with New York at equal spend and propose a copy test for the weakest step. Apply the latest effective shared cap.

### Fanout

**Corrected performance report** · [Input table](../09-fanout-marketing-attribution-and-reporting-audit/outputs/reconciliation.csv) · [See the output](../09-fanout-marketing-attribution-and-reporting-audit/CASE_STUDY.md)

[Brief and source files](../09-fanout-marketing-attribution-and-reporting-audit/) · [Delivery records](../09-fanout-marketing-attribution-and-reporting-audit/outputs/results.csv) · [Revisions](../09-fanout-marketing-attribution-and-reporting-audit/outputs/revisions.csv)

> Rebuild first cross-posts using the latest report available per delivery. Compare the result with adding every report. Show the impact on spend and ranking, then draft a correction for stakeholders.

### Cursor

**Scaling recommendation** · [Input table](../10-cursor-developer-acquisition-strategy/outputs/review_cost.csv) · [See the output](../10-cursor-developer-acquisition-strategy/CASE_STUDY.md)

[Brief and source files](../10-cursor-developer-acquisition-strategy/) · [Delivery records](../10-cursor-developer-acquisition-strategy/outputs/results.csv) · [Segments](../10-cursor-developer-acquisition-strategy/outputs/segments.csv)

> Compare cost per first passing review in each region. Reject ads above the starter-test failure limit even if video retention is strong. Return a capped spend plan and one line of copy to test.

### Training provider

**Client reporting** · [Input table](../11-b2b-training-lead-generation/campaign.csv) · [See the output](../11-b2b-training-lead-generation/CASE_STUDY.md)

> Use the anonymised campaign totals to prepare a short client update. Separate reported numbers from calculations. Show the arithmetic, explain the limits and tell sales what to collect before a budget increase.

## Ask ChatGPT to challenge the result

> Which assumption could reverse your recommendation? Show the underlying rows, rerun the comparison without that assumption and explain what I should check before launch.

For example, [Target](../02-target-apple-product-profitability-analysis/CASE_STUDY.md) has different product margins in two briefs. Using the same margin everywhere changes the buying decision. In [Fanout](../09-fanout-marketing-attribution-and-reporting-audit/CASE_STUDY.md), adding a superseded report inflates the result. In [NVIDIA](../06-nvidia-b2b-lead-generation-audit/CASE_STUDY.md), a blank result displayed as zero could stop a campaign early.

[Return to the portfolio](../README.md)
