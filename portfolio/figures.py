"""Chart house style for the case studies (spec: .claude/skills/chart-house-style/SKILL.md).

No external fonts or network. Every public function saves <filename>.png into study.out.
"""
from decimal import Decimal, ROUND_HALF_UP
import sys
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator, StrMethodFormatter
import pandas as pd

plt.rcParams.update({"font.family": "DejaVu Sans", "hatch.linewidth": 1.1, "text.parse_math": False})

# Palette roles
INK, INK2, GRID = "#0E1E2F", "#5B6B7B", "#E3E8EE"
CONTEXT, FOCUS, COMPARE = "#B9C4CF", "#1F4FD1", "#E0892B"
PASS, FAIL = "#1E7F4F", "#C8382A"
PENDING_FILL = "#F2F4F7"
# Aliases so existing callers keep working
GREY, PALE, ALERT = INK2, CONTEXT, FAIL

W = 11.4          # figure width, inches
TOP = 1.55        # inches above the axes (kicker, title, subtitle)
SIDE = (.048, .95)  # figure-fraction left/right margins


def fmt(x, kind="usd"):
    number = Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    if kind == "usd":
        return f"${number:,.2f}"
    if kind == "pct":
        return f"{number:,.2f}%"
    return f"{x:,.0f}"


def _colour(c):
    """Map any legacy colour (brand accents included) onto the palette."""
    if c in (FOCUS, CONTEXT, COMPARE, PASS, FAIL, INK):
        return c
    return CONTEXT if c in (INK2,) else FOCUS


def canvas(study, title, subtitle, foot="", left=.24, height=5.5, source=None, bottom=1.55,
           filename="*", skill=None):
    """Blank house-style figure. Returns (fig, ax). `foot` is the note under the rule;
    `source` defaults to a line built from the study folder."""
    H = height
    source = source or f"Source: {study.folder.name} outputs/{filename}.csv · HackerRank exercise data"
    fig = plt.figure(figsize=(W, H), facecolor="white")
    l, r = SIDE
    ax = fig.add_axes([left, bottom/H, r-left, (H-TOP-bottom)/H])
    kicker = f"{study.folder.name[:2]} · {study.brand} · {skill or getattr(study, 'skill', 'Paid media')}".upper()
    fig.text(l, 1-.38/H, kicker, size=9.5, weight="bold", color=INK, va="center")
    fig.text(l, 1-.80/H, title, size=18, weight="bold", color=INK, va="center")
    fig.text(l, 1-1.17/H, subtitle, size=11, color=INK2, va="center")
    fig.add_artist(plt.Line2D([l, r], [.86/H]*2, color=GRID, lw=1, transform=fig.transFigure))
    if foot:
        fig.text(l, .53/H, foot, size=9, color=INK2, va="center")
    fig.text(l, .26/H, source, size=9, color=INK2, va="center")
    ax.spines[:].set_visible(False)
    ax.set_axisbelow(True)
    ax.tick_params(axis="both", length=0, pad=8, colors=INK2, labelsize=10.5)
    return fig, ax


def finish(study, fig, filename):
    fig.savefig(study.out / (filename + ".png"), dpi=160, facecolor="white")
    plt.close(fig)


def _grid_x(ax):
    ax.grid(axis="x", color=GRID, lw=.8)


def _limit_line(ax, limit, label, ha="left"):
    ax.axvline(limit, color=INK, ls=(0, (4, 3)), lw=1.3, zorder=2)
    ax.text(limit, 1.015, label, transform=ax.get_xaxis_transform(), size=10, weight="bold",
            color=INK, ha=ha, va="bottom")


def bars(study, filename, title, sub, labels, values, xlabel, foot="", kind="usd",
         colours=None, annotations=None, limit=None, left=.245, source=None,
         limit_label=None, hatch=None, between=None):
    """Horizontal bars in the given order. NaN or hatch[i] = pending (hatched, word "Pending").
    A FAIL/PASS-coloured bar always carries the word "Fails"/"Pass" in its label.
    `between` = n-1 short strings printed between adjacent bars (used by funnel)."""
    values = list(values)
    n = len(values)
    colours = [_colour(c) for c in (colours or [FOCUS]*n)]
    hatch = list(hatch) if hatch is not None else [False]*n
    pitch = .74 if between else .58
    fig, ax = canvas(study, title, sub, foot, left, max(4.6, TOP + 1.55 + .35 + n*pitch),
                     source, filename=filename)
    nums = [0 if pd.isna(v) else v for v in values]
    top = max([limit or 0] + nums) or 1
    for i, v in enumerate(values):
        if pd.isna(v) or hatch[i]:
            hatch[i] = True
            w = nums[i]  # no value yet: draw no bar, so length never implies a number
            ax.barh(i, w, height=.55, color=PENDING_FILL, edgecolor=CONTEXT, hatch="//", lw=0)
        else:
            ax.barh(i, nums[i], height=.55, color=colours[i], lw=0)
    ax.set_yticks(range(n), labels, fontsize=10.5, color=INK)
    ax.set_ylim(n-.45, -.6)
    ax.xaxis.set_major_locator(MaxNLocator(nbins=6, integer=kind == "number"))
    ax.xaxis.set_major_formatter(StrMethodFormatter("{x:,g}"))
    _grid_x(ax)
    ax.set_xlabel(xlabel, color=INK2, labelpad=8, size=10.5)
    if limit is not None:
        lbl = limit_label or "Limit " + {"usd": f"${limit:g}", "pct": f"{limit:g}%"}.get(kind, f"{limit:g}")
        _limit_line(ax, limit, lbl)
    texts = []
    for i, v in enumerate(values):
        label = annotations[i] if annotations else ("Pending" if pd.isna(v) else fmt(v, kind))
        low = label.lower()
        if hatch[i] and "pending" not in low:
            label += "   Pending"
        elif colours[i] == FAIL and not hatch[i] and "fail" not in low:
            label += "   Fails"
        elif colours[i] == PASS and not hatch[i] and "pass" not in low:
            label += "   Pass"
        x = max(nums[i], limit or 0) + top*.015
        texts.append((x, ax.text(x, i, label, va="center", fontsize=10.5, weight="bold", color=INK,
                                 bbox=dict(facecolor="white", edgecolor="none", pad=1.2), zorder=3)))
    for i, s in enumerate(between or []):
        ax.text(0, i+.5, s, va="center", size=9.5, color=INK2, bbox=dict(facecolor="white", edgecolor="none", pad=1))
    # size the x range so the longest value label fits inside the axes
    fig.canvas.draw()
    rend = fig.canvas.get_renderer()
    wpx = ax.get_window_extent().width
    xmax = top*1.05
    for x, t in texts:
        tw = t.get_window_extent(rend).width + 8
        xmax = max(xmax, x*wpx/(wpx - tw))
    ax.set_xlim(0, xmax)
    finish(study, fig, filename)


def cost_chart(study, rows, title, sub, unit, foot, source=None):
    """Cost per result by market/ad. Pass = green, Fails = red, anything else = hatched Pending."""
    r = rows[rows.eligible.eq(1)].sort_values(["region", "cpa_usd"])
    status = ["pass" if x == "clears" else "fails" if x == "fails" else "pending" for x in r.reported_decision]
    colours = [{"pass": PASS, "fails": FAIL}.get(s, CONTEXT) for s in status]
    labels = [f"{x.region}   /   ad {x.ad_id[3:]}" for x in r.itertuples()]
    notes = [fmt(x.cpa_usd) + "   " + {"pass": "Pass", "fails": "Fails", "pending": "Pending"}[s]
             for x, s in zip(r.itertuples(), status)]
    bars(study, "cost", title, sub, labels, r.cpa_usd, unit, foot, colours=colours, annotations=notes,
         hatch=[s == "pending" for s in status], source=source)


def retention(study, title, sub, foot, source=None):
    seg = study.segments
    last = (seg[seg.eligible.eq(1)].sort_values("segment_end_ms")
            .groupby("delivery_id", as_index=False).tail(1)
            .sort_values(["segment_end_ms", "ad_id", "region"]))
    labels = [f"{x.region}   /   {x.ad_id[3:]}   /   {x.segment_end_ms/1000:.3f}s" for x in last.itertuples()]
    colours = [FOCUS if ms == last.segment_end_ms.min() else CONTEXT for ms in last.segment_end_ms]
    bars(study, "retention", title, sub, labels, last.retained_pct, "Share of initial plays still watching (%)",
         foot, "pct", colours=colours, left=.33, source=source)


def funnel(study, filename, title, sub, labels, values, xlabel, foot="", kind="number",
           colours=None, source=None, left=.245):
    """Funnel as horizontal bars, top step first, with the step-to-step % printed between bars.
    Default colours: context bars, the final step in Focus."""
    values = list(values)
    between = [f"↓ {b/a*100:.1f}% continue" if a else "" for a, b in zip(values, values[1:])]
    colours = colours or [CONTEXT]*(len(values)-1) + [FOCUS]
    bars(study, filename, title, sub, labels, values, xlabel, foot, kind, colours=colours,
         left=left, source=source, between=between)


def dumbbell(study, filename, title, sub, labels, a, b, a_name, b_name, xlabel, foot="",
             kind="usd", source=None, left=.245):
    """Two values per item: a (Context dot) and b (Focus dot), joined by a bar; series direct-labelled."""
    n = len(labels)
    fig, ax = canvas(study, title, sub, foot, left, max(4.6, TOP + 1.55 + .35 + n*.6), source, filename=filename)
    lo, hi = min(min(a), min(b)), max(max(a), max(b))
    pad = (hi-lo or abs(hi) or 1)*.2
    for i in range(n):
        ax.plot([a[i], b[i]], [i, i], color=CONTEXT, lw=3, solid_capstyle="round", zorder=1)
        for v, c, other in ((a[i], CONTEXT, b[i]), (b[i], FOCUS, a[i])):
            ax.scatter([v], [i], s=75, color=c, zorder=3, lw=0)
            ax.text(v + (-1 if v < other else 1)*pad*.12, i, fmt(v, kind), size=10.5, weight="bold", color=INK,
                    ha="right" if v < other else "left", va="center")
    ax.set_yticks(range(n), labels, fontsize=10.5, color=INK)
    ax.set_ylim(n-.45, -.6)
    ax.set_xlim(lo-pad, hi+pad)
    ax.xaxis.set_major_locator(MaxNLocator(nbins=6))
    ax.xaxis.set_major_formatter(StrMethodFormatter("{x:,g}"))
    _grid_x(ax)
    ax.set_xlabel(xlabel, color=INK2, labelpad=8, size=10.5)
    tr = ax.get_xaxis_transform()
    for name, v, c, other in ((a_name, a[0], INK2, b[0]), (b_name, b[0], FOCUS, a[0])):
        ax.text(v, 1.015, name, transform=tr, size=10.5, weight="bold", color=c, va="bottom",
                ha="right" if v < other else "left")
    finish(study, fig, filename)


def _spread(ys, gap):
    """Nudge values apart so labels keep `gap` between them. Returns positions in input order."""
    order = sorted(range(len(ys)), key=lambda i: ys[i])
    pos = {}
    prev = None
    for i in order:
        pos[i] = ys[i] if prev is None else max(ys[i], prev + gap)
        prev = pos[i]
    shift = (sum(ys) - sum(pos.values()))/len(ys)  # recentre so labels stay near their points
    return [pos[i] + shift for i in range(len(ys))]


def slope(study, filename, title, sub, labels, a, b, a_name, b_name, foot="", kind="usd",
          source=None, highlight=None):
    """Two columns, one line per item. `highlight` = indices in Focus (default: biggest change)."""
    n = len(labels)
    H = max(4.8, TOP + 1.0 + .4 + n*.5)
    fig, ax = canvas(study, title, sub, foot, .04, H, source, bottom=1.0, filename=filename)
    if highlight is None:
        highlight = [max(range(n), key=lambda i: abs(b[i]-a[i]))]
    lo, hi = min(min(a), min(b)), max(max(a), max(b))
    span = hi-lo or 1
    gap = span*.36/ max(1, H-TOP-1.5)  # 0.5 in of axis height per label, in data units
    ya, yb = _spread(list(a), gap), _spread(list(b), gap)
    for i in range(n):
        hl = i in highlight
        c = FOCUS if hl else CONTEXT
        ax.plot([0, 1], [a[i], b[i]], color=c, lw=2.4 if hl else 2, marker="o", ms=7, zorder=3 if hl else 2)
        w = "bold" if hl else "normal"
        ax.text(-.04, ya[i], f"{labels[i]}   {fmt(a[i], kind)}", ha="right", va="center", size=10.5, weight=w, color=INK)
        ax.text(1.04, yb[i], f"{fmt(b[i], kind)}   {labels[i]}", ha="left", va="center", size=10.5, weight=w, color=INK)
    ax.set_xlim(-.75, 1.75)
    ax.set_ylim(lo-span*.1, hi+span*.12)
    ax.set_xticks([])
    ax.set_yticks([])
    tr = ax.get_xaxis_transform()
    ax.text(0, 1.02, a_name, transform=tr, ha="center", va="bottom", size=11, weight="bold", color=INK2)
    ax.text(1, 1.02, b_name, transform=tr, ha="center", va="bottom", size=11, weight="bold", color=INK)
    finish(study, fig, filename)


def waterfall(study, filename, title, sub, total, items, ylabel="", foot="", kind="usd",
              total_label="Budget", remainder_label="Unallocated", source=None):
    """Total, then each allocation stepping down, then the remainder (total - allocations) in Focus."""
    names = [total_label] + [x[0] for x in items] + [remainder_label]
    amounts = [x[1] for x in items]
    remainder = total - sum(amounts)
    fig, ax = canvas(study, title, sub, foot, .09, 5.2, source, bottom=1.3, filename=filename)
    level = total
    ax.bar(0, total, width=.58, color=INK2, lw=0)
    tops = [total]
    for i, v in enumerate(amounts, 1):
        ax.bar(i, v, bottom=level-v, width=.58, color=CONTEXT, lw=0)
        ax.plot([i-1-.29 if i == 1 else i-1+.29, i-.29], [level, level], color=INK2, lw=.8, zorder=1)
        level -= v
        tops.append(level+v)
    k = len(amounts)+1
    ax.plot([k-1+.29, k-.29], [level, level], color=INK2, lw=.8, zorder=1)
    ax.bar(k, remainder, width=.58, color=FOCUS, lw=0)
    for x, y, v in [(0, total, total)] + [(i, tops[i], amounts[i-1]) for i in range(1, k)] + [(k, remainder, remainder)]:
        sign = "−" if 0 < x < k else ""
        ax.text(x, y + total*.015, sign + fmt(v, kind), ha="center", va="bottom", size=10.5, weight="bold", color=INK)
    ax.set_xticks(range(len(names)), [textwrap.fill(s, 13) for s in names], size=10.5, color=INK)
    ax.set_xlim(-.6, k+.6)
    ax.set_ylim(0, total*1.12)
    ax.yaxis.set_major_locator(MaxNLocator(nbins=5))
    ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,g}"))
    ax.grid(axis="y", color=GRID, lw=.8)
    ax.set_ylabel(ylabel, color=INK2, size=10.5, labelpad=8)
    finish(study, fig, filename)


def line_moment(study, filename, title, sub, x, y, span, span_label, xlabel, ylabel, foot="",
                kind="pct", label_at=None, source=None, left=.075):
    """Line with the key interval shaded and annotated. Labels the endpoints, plus x values in `label_at`."""
    fig, ax = canvas(study, title, sub, foot, left, 5.6, source, filename=filename)
    ax.axvspan(*span, color=FOCUS, alpha=.10, lw=0)
    ax.plot(x, y, color=FOCUS, lw=2, marker="o", ms=6, zorder=3)
    marked = {0, len(x)-1} | {i for i, v in enumerate(x) if label_at and v in label_at}
    for i in sorted(marked):
        ax.annotate(fmt(y[i], kind), (x[i], y[i]), xytext=(0, 10), textcoords="offset points",
                    ha="center", size=10.5, weight="bold", color=INK)
    ax.set_ylim(min(0, min(y)), max(y)*1.18)
    ax.text((span[0]+span[1])/2, 1-.03, span_label, transform=ax.get_xaxis_transform(), ha="center", va="top",
            size=10.5, weight="bold", color=INK)
    ax.grid(axis="y", color=GRID, lw=.8)
    ax.set_xlabel(xlabel, color=INK2, size=10.5, labelpad=8)
    ax.set_ylabel(ylabel, color=INK2, size=10.5, labelpad=10)
    finish(study, fig, filename)


def stat_panel(study, filename, title, sub, stats, foot="", source=None):
    """1-4 big numbers. stats = [(number_text, label), ...] or (number_text, label, detail)."""
    stats = list(stats)[:4]
    fig, ax = canvas(study, title, sub, foot, .048, 4.1, source, bottom=1.0, filename=filename)
    ax.axis("off")
    k = len(stats)
    for i, s in enumerate(stats):
        x = i/k + .005
        ax.plot([x, x+.9/k], [.98, .98], color=FOCUS if i == 0 else CONTEXT, lw=3, transform=ax.transAxes,
                solid_capstyle="butt", clip_on=False)
        ax.text(x, .78, s[0], size=38 if k > 2 else 46, weight="bold", color=INK, va="center", transform=ax.transAxes)
        ax.text(x, .48, "\n".join(textwrap.wrap(s[1], int(26/ (k/2.5 if k > 2 else 1)))), size=11.5,
                color=INK, va="top", transform=ax.transAxes)
        if len(s) > 2:
            ax.text(x, .2, "\n".join(textwrap.wrap(s[2], 30)), size=10, color=INK2, va="top", transform=ax.transAxes)
    finish(study, fig, filename)


if __name__ == "__main__":
    from pathlib import Path
    from types import SimpleNamespace
    import tempfile
    out = Path(sys.argv[1] if len(sys.argv) > 1 else tempfile.gettempdir()) / "charts"
    out.mkdir(parents=True, exist_ok=True)
    st = SimpleNamespace(folder=Path("00-sample-study"), brand="Sample", accent="#FF00FF", out=out)
    nan = float("nan")
    bars(st, "s_bars", "SAMPLE: Ad C is the cheapest result but breaks the limit",
         "Cost per qualified lead, USD · 5 ads, one market",
         ["Ad A", "Ad B", "Ad C", "Ad D", "Ad E"], [41.2, 38.5, 22.1, 55.0, nan], "Cost per lead (USD)",
         "Placeholder data, not from any study.", colours=[PASS, PASS, FAIL, CONTEXT, CONTEXT],
         limit=45,
         limit_label="No-show limit $45")
    funnel(st, "s_funnel", "SAMPLE: Only 2 in 100 impressions become a booking",
           "Eligible deliveries, count at each step", ["Impressions", "Clicks", "Bookings", "Test drives"],
           [100000, 8200, 1900, 1210], "Count")
    dumbbell(st, "s_dumbbell", "SAMPLE: The new opener cut cost in all three markets",
             "Cost per demo, USD · before and after", ["Northeast", "South", "West Coast"],
             [120.5, 98.0, 143.2], [53.1, 61.4, 88.0], "Before", "After", "Cost per demo (USD)")
    slope(st, "s_slope", "SAMPLE: Texas overtook New York on cost per activation",
          "Cost per activated team, USD", ["New York", "Texas", "California", "Ohio", "Florida"],
          [80, 95, 110, 112, 140], [90, 70, 105, 118, 150], "Draft stage", "Published")
    waterfall(st, "s_waterfall", "SAMPLE: $18,500 of the $50,000 budget stays unallocated",
              "Budget allocation, USD", 50000, [("Search", 14000), ("Social feed", 11500), ("Video", 6000)],
              "USD")
    line_moment(st, "s_line", "SAMPLE: Retention fell 48 points in the first three seconds",
                "Share of initial plays still watching (%) by elapsed second", list(range(11)),
                [100, 74, 61, 52, 47, 44, 41, 40, 38, 37, 36], (0, 3), "First three seconds",
                "Elapsed video time (seconds)", "Plays retained (%)", label_at=[3])
    stat_panel(st, "s_stat", "SAMPLE: One dashboard figure hides three different zeros",
               "Counts for the reporting period", [("0", "Downloads shown", "Dashboard value"),
                                                   ("3", "Distinct causes", "Tracking, access, demand"),
                                                   ("61", "Rows checked")])
    print("rendered", sorted(p.name for p in out.glob("s_*.png")))
