# Training provider | How much can four campaign figures tell a client?

[ChatGPT for Marketing](../README.md) · Lungelo Sibisi · Client reporting

| **Brand** | Accredited training provider (anonymised) |
|---|---|
| **Project** | B2B Training Lead Generation |
| **Core skill** | Paid social and conversion optimisation |
| **One-line result** | 85 leads at R340 each imply about R28,900 in spend. Channel profitability is still unknown. |

## The assignment

My later reporting brief, summarised

> Prepare a client update from my anonymised training campaign totals.

I ran this campaign. ChatGPT used my summary to calculate the estimates, build the charts and draft a client update.

[**Read the case study**](CASE_STUDY.md) · [Campaign summary](campaign.csv) · [Results and calculations](outputs/results.csv)

**Real client work** · Freelance paid media and digital marketing consultant · South Africa · ZAR

## Try this prompt

Use the anonymised campaign totals to prepare a short client update. Separate reported numbers from calculations. Show the arithmetic, explain the limits and tell sales what to collect before a budget increase.

[Files and instructions](../prompts/README.md#training-provider) · [Main evidence table](outputs/results.csv) · [ChatGPT’s recommendation](CASE_STUDY.md)

## What the data shows

![85 reported B2B leads across Meta and LinkedIn over three months, at R340 per lead](outputs/leads.png)

![Relative change in landing-page conversion with the original rate indexed to 100 and the new rate at 118](outputs/conversion.png)

## Reproduce the calculations

Run `python 11-b2b-training-lead-generation/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) loads one anonymised row into an in-memory SQLite database and runs the [SQL](queries.sql). It writes the table and both charts.

The [source row](campaign.csv) contains the four figures I reported for this project. The monthly mean, implied spend and conversion indices are calculations. The original client reports and individual lead records remain private. The public files let readers check the arithmetic. They do not independently verify the underlying campaign.

[Back to the portfolio](../README.md)
