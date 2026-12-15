"""Combine the ten delivery ledgers and spend plans into one flat table for Looker Studio."""
from pathlib import Path
from types import SimpleNamespace
import re
import sys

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


def draw_overview(data):
    """dashboard/overview.png: how every delivery in the ten exercises ended against its quality limit."""
    sys.path.insert(0, str(ROOT))
    from matplotlib.patches import Patch
    from portfolio.figures import CONTEXT, FAIL, INK, PASS, PENDING_FILL, canvas, finish

    groups = [("Pass", ["clears"], PASS), ("Fails", ["fails"], FAIL), ("Pending", ["pending"], PENDING_FILL),
              ("No decision", ["ineligible", "closed", "zero outcomes"], CONTEXT)]
    assert set(data.decision) == {d for _, ds, _ in groups for d in ds}, "A new decision needs a group"
    counts = data.groupby(["study", "brand", "decision"]).size().unstack(fill_value=0).reset_index()
    sums = {name: int(sum(data.decision.eq(d).sum() for d in ds)) for name, ds, _ in groups}
    study = SimpleNamespace(folder=Path("00-portfolio"), brand="Portfolio", out=OUT.parent)
    fig, ax = canvas(study, f"{sums['Pass']} of {len(data)} deliveries Pass their limit; {sums['Fails']} Fail, "
                     f"{sums['Pending']} are Pending", f"Deliveries by quality-limit decision, count · "
                     f"{data.study.nunique()} exercises, one row per ad delivery",
                     "No decision = ineligible, closed or zero-outcome deliveries, which get no quality verdict.",
                     left=.15, height=7.6, source=f"Source: dashboard/portfolio_results.csv · {len(data)} "
                     f"deliveries across {data.study.nunique()} exercises")
    fig.texts[0].set_text("PORTFOLIO · ALL TEN EXERCISES")
    for y, row in enumerate(counts.itertuples()):
        left = 0
        for name, ds, colour in groups:
            n = int(sum(getattr(row, d.replace(" ", "_"), 0) for d in ds))
            if not n:
                continue
            ax.barh(y, n, left=left, height=.62, color=colour, edgecolor="white" if name != "Pending" else CONTEXT,
                    hatch="//" if name == "Pending" else None, lw=1 if name != "Pending" else 0)
            ax.text(left + n/2, y, str(n), ha="center", va="center", size=10, weight="bold",
                    color="white" if name in ("Pass", "Fails") else INK)
            left += n
        ax.text(left + .4, y, f"{left} deliveries", va="center", size=10, color=INK)
    ax.set_yticks(range(len(counts)), [f"{r.study:02d}   {r.brand}" for r in counts.itertuples()], size=10.5, color=INK)
    ax.set_ylim(len(counts) - .4, -1.25)
    ax.set_xlim(0, counts.drop(columns=["study", "brand"]).sum(axis=1).max() + 5)
    ax.grid(axis="x", color="#E3E8EE", lw=.8)
    ax.set_xlabel("Deliveries (count)", color="#5B6B7B", size=10.5, labelpad=8)
    ax.legend([Patch(facecolor=c, edgecolor=CONTEXT if n == "Pending" else c, hatch="//" if n == "Pending" else None)
               for n, _, c in groups], [f"{n}  {sums[n]}" for n, _, _ in groups], ncol=4, frameon=False,
              loc="upper left", bbox_to_anchor=(0, 1.0), fontsize=10.5, handlelength=1.2, columnspacing=2)
    finish(study, fig, "overview")


draw_overview(table)


def summary_lines(data):
    """Publish the same figures in GitHub for readers without Google access."""
    totals = data[["spend_usd", "spend_zar", "clicks"]].sum()
    eligible = data.loc[data.decision == "clears", "spend_usd"].sum()
    lines = [
        "## Where did the spend go?",
        "",
        f"The {len(data)} exercise deliveries generated **{totals.clicks:,.0f} clicks** "
        f"on **${totals.spend_usd:,.2f} (R{totals.spend_usd * ZAR_PER_USD:,.0f})** in spend. "
        f"Ads that qualified for another booking accounted for **{eligible / totals.spend_usd:.1%}** "
        "of that spend.",
        "",
    ]
    for field, label in [("decision", "Booking decision"), ("brand", "Brand")]:
        grouped = data.groupby(field)[["spend_usd", "spend_zar", "clicks"]].sum()
        lines.extend([f"| {label} | Spend (USD) | Spend (ZAR) | Clicks |", "|---|---:|---:|---:|"])
        for row in grouped.sort_values("spend_usd", ascending=False).itertuples():
            lines.append(f"| {row.Index} | ${row.spend_usd:,.2f} | R{row.spend_usd * ZAR_PER_USD:,.0f} | {row.clicks:,} |")
        lines.append("")
    return "\n".join(lines)


readme = OUT.with_name("README.md")
before, start, rest = readme.read_text(encoding="utf-8").partition("<!-- summary:start -->")
_, end, after = rest.partition("<!-- summary:end -->")
if not start or not end:
    raise ValueError("Dashboard summary markers are missing")
with readme.open("w", encoding="utf-8", newline="\n") as doc:
    doc.write(before + start + "\n" + summary_lines(table) + end + after)
