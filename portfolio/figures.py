"""Presentation defaults shared by the case studies. No external fonts or network."""
from decimal import Decimal, ROUND_HALF_UP

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator, StrMethodFormatter
import pandas as pd

INK = "#14263B"
GREY = "#486074"
PALE = "#A7B9C9"
ALERT = "#BB451F"
GRID = "#DFE6EC"


def fmt(x, kind="usd"):
    number = Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    if kind == "usd":
        return f"${number:,.2f}"
    if kind == "pct":
        return f"{number:,.2f}%"
    return f"{x:,.0f}"


def canvas(study, title, subtitle, foot, left=.24, height=5.5):
    fig = plt.figure(figsize=(11.4, height), facecolor="white")
    ax = fig.add_axes([left, .224, .947-left, .497])
    fig.text(.048, .914, f"{study.folder.name[:2]}    /    {study.brand.upper()}",
             size=10, weight="bold", color=study.accent)
    fig.text(.949, .914, "PAID MEDIA     /     EXERCISE DATA", size=8.5,
             weight="bold", ha="right", color=GREY)
    fig.text(.046, .817, title, size=19, weight="bold", color=INK)
    fig.text(.048, .754, subtitle, size=11, color=GREY)
    fig.add_artist(plt.Line2D([.048, .949], [.109, .109], color=GRID, lw=1, transform=fig.transFigure))
    fig.text(.048, .047, foot, size=9.5, color=GREY)
    ax.spines[:].set_visible(False)
    ax.set_axisbelow(True)
    ax.tick_params(axis="both", length=0, pad=8, colors=GREY, labelsize=10)
    return fig, ax


def finish(study, fig, filename):
    fig.savefig(study.out / (filename + ".png"), dpi=160, facecolor="white")
    plt.close(fig)


def bars(study, filename, title, sub, labels, values, xlabel, foot, kind="usd",
         colours=None, annotations=None, limit=None, left=.245):
    values = list(values)
    colours = colours or [study.accent]*len(values)
    fig, ax = canvas(study, title, sub, foot, left, max(5.5, 3.45 + len(values)*.53))
    nums = [0 if pd.isna(v) else v for v in values]
    top = max([limit or 0] + nums) or 1
    ax.barh(range(len(nums)), nums, color=colours, height=.54)
    ax.set_yticks(range(len(nums)), labels, fontsize=10.5, color=INK)
    ax.set_ylim(len(nums)-.48, -.58)
    ax.set_xlim(0, top * (1.46 if annotations else 1.26))
    ax.xaxis.set_major_locator(MaxNLocator(nbins=6, integer=kind=="number"))
    ax.xaxis.set_major_formatter(StrMethodFormatter("{x:,g}"))
    ax.grid(axis="x", color=GRID, lw=.8)
    ax.set_xlabel(xlabel, color=GREY, labelpad=8, size=10)
    if limit is not None:
        ax.axvline(limit, color=INK, ls=(0, (3, 3)), lw=1.3)
    for i, v in enumerate(values):
        label = annotations[i] if annotations else ("Pending" if pd.isna(v) else fmt(v, kind))
        ax.text(max(nums[i], limit or 0)+top*.018, i, label, va="center", fontsize=10.5, weight="bold", color=INK,
                bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
    finish(study, fig, filename)


def cost_chart(study, rows, title, sub, unit, foot):
    r = rows[rows.eligible.eq(1)].sort_values(["region","cpa_usd"])
    colours = [study.accent if x=="clears" else ALERT if x=="fails" else PALE for x in r.reported_decision]
    labels = [f"{x.region}   /   {x.ad_id[3:]}" for x in r.itertuples()]
    notes = [fmt(x.cpa_usd)+"   "+("pass" if x.reported_decision=="clears" else x.reported_decision)
             for x in r.itertuples()]
    bars(study, "cost", title, sub, labels, r.cpa_usd, unit, foot, colours=colours, annotations=notes)


def retention(study, title, sub, foot):
    seg = study.segments
    last = (seg[seg.eligible.eq(1)].sort_values("segment_end_ms")
            .groupby("delivery_id", as_index=False).tail(1)
            .sort_values(["segment_end_ms","ad_id","region"]))
    labels = [f"{x.region}   /   {x.ad_id[3:]}   /   {x.segment_end_ms/1000:.3f}s" for x in last.itertuples()]
    colours = [study.accent if ms==last.segment_end_ms.min() else GREY for ms in last.segment_end_ms]
    bars(study, "retention", title, sub, labels, last.retained_pct, "Share of initial plays still watching (%)",
         foot, "pct", colours=colours, left=.33)
