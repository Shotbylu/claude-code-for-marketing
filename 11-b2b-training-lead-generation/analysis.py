"""Recreate the published calculations from one client campaign summary (figures from my CV)."""
from contextlib import closing
from pathlib import Path
from types import SimpleNamespace
import sqlite3
import sys

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.figures import CONTEXT, FOCUS, bars, stat_panel

HERE = Path(__file__).resolve().parent
OUT = HERE / "outputs"
# figures.py only needs a folder name, a brand label, a kicker skill and an output folder.
STUDY = SimpleNamespace(folder=HERE, brand="B2B training", skill="Paid social and conversion optimisation", out=OUT)
SOURCE = (f"Source: {HERE.name} outputs/results.csv, campaign.csv · "
          "Client campaign summary from my CV, no customer-level data")


def results():
    source = pd.read_csv(HERE / "campaign.csv")
    if len(source) != 1 or source.isna().any().any() or source.loc[0, "months"] <= 0:
        raise ValueError("Expected one complete aggregate for a positive period")
    with closing(sqlite3.connect(":memory:")) as db:
        source.to_sql("campaign", db, index=False)
        return pd.read_sql_query((HERE / "queries.sql").read_text(encoding="utf-8"), db)


def lead_chart(row):
    stat_panel(STUDY, "leads", f"{row.leads:.0f} B2B leads at R{row.cpl_zar:,.0f} each over {row.months:.0f} months",
               "Leads and cost per lead, reported · Meta and LinkedIn combined, whole campaign period",
               [(f"{row.leads:.0f}", "B2B leads", "Meta and LinkedIn combined"),
                (f"R{row.cpl_zar:,.0f}", "Cost per lead", "Reported campaign average"),
                (f"{row.mean_leads_per_month:.2f}", "Mean leads per month", f"{row.leads:.0f} divided by {row.months:.0f} months"),
                (f"R{row.implied_spend_zar:,.0f}", "Implied spend", f"Estimate: {row.leads:.0f} × R{row.cpl_zar:,.0f}")],
               "Monthly totals and channel split are private, so no channel can be named the winner.", source=SOURCE)


def conversion_chart(row):
    bars(STUDY, "conversion", f"Landing-page conversion rose {row.conversion_lift_pct:g}%, from index 100 to {row.conversion_index_after:g}",
         "Landing-page conversion index, baseline = 100 · before and after the page changes, relative change",
         ["Before changes", "After changes"], [row.conversion_index_before, row.conversion_index_after],
         "Landing-page conversion index (baseline = 100)",
         "Reported change, measured across a tracking rebuild. Index points, not conversion rates.",
         "number", colours=[CONTEXT, FOCUS], source=SOURCE)


def main():
    OUT.mkdir(exist_ok=True)
    report = results()
    report.to_csv(OUT / "results.csv", index=False, lineterminator="\n")
    for chart in (lead_chart, conversion_chart):
        chart(report.iloc[0])


if __name__ == "__main__":
    main()
