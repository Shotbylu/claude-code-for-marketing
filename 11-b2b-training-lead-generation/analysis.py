"""Recreate the published calculations from one anonymised campaign summary."""
from contextlib import closing
from pathlib import Path
import sqlite3

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).resolve().parent
OUT = HERE / "outputs"
INK, GREY, GRID, TEAL = "#14263B", "#486074", "#DFE6EC", "#007561"


def results():
    source = pd.read_csv(HERE / "campaign.csv")
    if len(source) != 1 or source.isna().any().any() or source.loc[0, "months"] <= 0:
        raise ValueError("Expected one complete aggregate for a positive period")
    with closing(sqlite3.connect(":memory:")) as db:
        source.to_sql("campaign", db, index=False)
        return pd.read_sql_query((HERE / "queries.sql").read_text(encoding="utf-8"), db)


def page(title, subtitle, note):
    fig = plt.figure(figsize=(11.4, 5.5), facecolor="white")
    fig.text(.048, .914, "11    /    B2B TRAINING", size=10, weight="bold", color=TEAL)
    fig.text(.949, .914, "PAID MEDIA     /     CLIENT WORK", size=8.5, weight="bold",
             ha="right", color=GREY)
    fig.text(.046, .817, title, size=19, weight="bold", color=INK)
    fig.text(.048, .754, subtitle, size=11, color=GREY)
    fig.add_artist(plt.Line2D([.048, .949], [.109, .109], color=GRID,
                              lw=1, transform=fig.transFigure))
    fig.text(.048, .047, note, size=9.5, color=GREY)
    return fig


def lead_chart(row):
    fig = page(f"{row.leads:.0f} business leads at R{row.cpl_zar:,.0f} each",
               "Meta and LinkedIn combined   /   Each dot represents one reported lead",
               "Anonymised campaign summary  •  The monthly average uses the whole period. Individual monthly totals are private.")
    # The dot positions simply count the total. They carry no time or channel data.
    ax = fig.add_axes([.043, .22, .572, .43])
    dots = range(int(row.leads))
    width = 17
    ax.scatter([i % width for i in dots], [i // width for i in dots], s=173, c=TEAL)
    ax.set(xlim=(-.6, width - .4), ylim=((len(dots) - 1) // width + .7, -.7))
    ax.set_aspect("equal")
    ax.axis("off")
    fig.add_artist(plt.Line2D([.655, .655], [.224, .646], color=GRID,
                              lw=1, transform=fig.transFigure))
    for y, number, detail in [(.53, f"{row.months:.0f} months", "Campaign duration"),
                              (.29, f"{row.mean_leads_per_month:.2f}", "Mean leads per month")]:
        fig.text(.697, y, number, size=25, weight="bold", color=INK)
        fig.text(.7, y - .058, detail, size=11, color=GREY)
    return fig


def conversion_chart(row):
    fig = page(f"Landing-page conversion rose by {row.conversion_lift_pct:g}%",
               "Relative change   /   The original conversion rate is indexed to 100",
               "Anonymised campaign summary  •  The underlying rates and visitor counts are private. These values are index points.")
    ax = fig.add_axes([.20, .267, .74, .425])
    values = [row.conversion_index_before, row.conversion_index_after]
    ax.barh([1, 0], values, color=["#A7B9C9", TEAL], height=.49)
    ax.set_yticks([1, 0], ["Before changes", "After changes"], color=INK)
    ax.set_xlim(0, max(values) * 1.12)
    ax.set_ylim(-.53, 1.53)
    ax.set_xlabel("Landing-page conversion index (baseline = 100)", color=GREY, labelpad=10)
    ax.spines[:].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis="x", color=GRID, lw=.8)
    ax.tick_params(length=0, pad=8, colors=GREY, labelsize=10.5)
    for y, value in zip([1, 0], values):
        ax.text(value + 2, y, f"{value:g}", va="center", weight="bold", size=12, color=INK)
    return fig


def main():
    OUT.mkdir(exist_ok=True)
    report = results()
    report.to_csv(OUT / "results.csv", index=False, lineterminator="\n")
    for name, chart in [("leads", lead_chart), ("conversion", conversion_chart)]:
        fig = chart(report.iloc[0])
        fig.savefig(OUT / f"{name}.png", dpi=160, facecolor="white")
        plt.close(fig)


if __name__ == "__main__":
    main()
