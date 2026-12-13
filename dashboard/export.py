"""Combine the ten delivery ledgers and spend plans into one flat table for Looker Studio."""
from pathlib import Path
import re

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent / "portfolio_results.csv"
# Fixed illustrative conversion. Exercise amounts are USD; rand is for reading only.
ZAR_PER_USD = 17.46
KEEP = ["case_id", "region", "platform", "channel", "audience", "ad_id", "spend_usd", "impressions",
        "clicks", "reported_outcomes", "cpa_usd", "guardrail_pct", "secondary_limit_pct", "passes",
        "cost_rank", "reported_decision"]

frames = []
for folder in sorted(p for p in ROOT.glob("[0-9][0-9]-*") if (p / "outputs" / "plan.csv").is_file()):
    skill = re.search(r"\| \*\*Core skill\*\* \| (.+?) \|", (folder / "README.md").read_text(encoding="utf-8")).group(1)
    rows = pd.read_csv(folder / "outputs" / "results.csv")
    plan = pd.read_csv(folder / "outputs" / "plan.csv")[["case_id", "scope_id", "ad_id", "conditional_usd"]]
    merged = rows.merge(plan, on=["case_id", "scope_id", "ad_id"], how="left")
    assert len(merged) == len(rows), folder.name  # the plan must not fan out the ledger
    frames.append(merged[KEEP + ["brand", "conditional_usd"]].assign(study=int(folder.name[:2]), core_skill=skill))

table = pd.concat(frames, ignore_index=True)
table["ctr_pct"] = (100 * table.clicks / table.impressions).round(2)
table["planned_budget_usd"] = table.pop("conditional_usd").fillna(0)
for usd in ["spend_usd", "cpa_usd", "planned_budget_usd"]:
    table[usd.replace("_usd", "_zar")] = (table[usd] * ZAR_PER_USD).round(2)
table = table.rename(columns={"cpa_usd": "cost_per_outcome_usd", "cpa_zar": "cost_per_outcome_zar",
                              "guardrail_pct": "quality_pct", "secondary_limit_pct": "quality_limit_pct",
                              "passes": "passes_quality", "reported_decision": "decision"})
front = ["study", "brand", "core_skill"]
table = table[front + [c for c in table.columns if c not in front]]
assert table.study.nunique() == 10
table.to_csv(OUT, index=False, lineterminator="\n")
print(f"Wrote {len(table)} rows to {OUT.relative_to(ROOT)}")


def summary_lines(data):
    """Publish the same figures in GitHub for readers without Google access."""
    totals = data[["spend_usd", "spend_zar", "clicks"]].sum()
    eligible = data.loc[data.decision == "clears", "spend_usd"].sum()
    lines = [
        "## Where did the spend go?",
        "",
        f"The {len(data)} exercise deliveries generated **{totals.clicks:,.0f} clicks** "
        f"on **${totals.spend_usd:,.2f} (R{totals.spend_zar:,.2f})** in spend. "
        f"Ads that qualified for another booking accounted for **{eligible / totals.spend_usd:.1%}** "
        "of that spend.",
        "",
    ]
    for field, label in [("decision", "Booking decision"), ("brand", "Brand")]:
        grouped = data.groupby(field)[["spend_usd", "spend_zar", "clicks"]].sum()
        lines.extend([f"| {label} | Spend (USD) | Spend (ZAR) | Clicks |", "|---|---:|---:|---:|"])
        for row in grouped.sort_values("spend_usd", ascending=False).itertuples():
            lines.append(f"| {row.Index} | ${row.spend_usd:,.2f} | R{row.spend_zar:,.2f} | {row.clicks:,} |")
        lines.append("")
    return "\n".join(lines)


readme = OUT.with_name("README.md")
before, start, rest = readme.read_text(encoding="utf-8").partition("<!-- summary:start -->")
_, end, after = rest.partition("<!-- summary:end -->")
if not start or not end:
    raise ValueError("Dashboard summary markers are missing")
with readme.open("w", encoding="utf-8", newline="\n") as doc:
    doc.write(before + start + "\n" + summary_lines(table) + end + after)
