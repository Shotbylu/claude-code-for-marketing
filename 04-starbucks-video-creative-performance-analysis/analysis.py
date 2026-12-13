"""Rebuild the Starbucks case from the bundled, read-only SQLite files."""
import math
from pathlib import Path
import sys

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.core import Study
from portfolio.figures import GREY, INK, PALE, bars, canvas, finish

study = Study(__file__, "Starbucks", ["case_01"], "#006241", video=True)
m = study.table("moments")
study.allocate()
# Manual viewing notes at whole seconds in the linked scheduled-pickup MP4.
shots = ["Drink extended", "Coffee break headline", "Headline to phone", "Order ahead in the app",
         "Phone to pickup picker", "Pickup time selector", "Slot options", "Slot selected",
         "Download and join", "Download and join", "End card"]
# Use linear attrition and uniform click timing ONLY inside a measured segment.
# The last five milliseconds stay separate so totals reconcile exactly.
timeline = []
for start in range(math.ceil(m.end_s.max())):
    end = min(start+1, m.end_s.max())
    active = m[(m.start_s < end) & (m.end_s > start)]
    final = active.iloc[-1]
    boundary = end == final.end_s
    exact = len(active)==1 and boundary and start == final.start_s
    plays = final.playbacks_at_start - final.lost*(end-final.start_s)/(final.end_s-final.start_s)
    clicks = sum((min(end,r.end_s)-max(start,r.start_s))*r.clicks_per_second for r in active.itertuples())
    timeline.append(dict(start_s=start, end_s=end, shot=shots[start],
                         plays_at_end=plays, retention_pct=100*plays/m.iloc[0].playbacks_at_start,
                         retention_basis="observed" if boundary else "estimated",
                         cta_clicks=clicks, click_basis="observed" if exact else "estimated",
                         segment_ids=" | ".join(active.segment_report_id)))
seconds = study.save("seconds", pd.DataFrame(timeline))
assert math.isclose(seconds.cta_clicks.sum(), m.cta_clicks.sum())

fig, ax = canvas(study, "490 playbacks ended in the first three seconds",
                 "Seattle pickup video   /   Dots show observed boundaries. Dashes interpolate between them.",
                 "Case 01  •  Delivery 03  •  The last observation is at 10.005 seconds. Per-second estimates are descriptive.",
                 left=.115)
ax.axvspan(3,4,color="#E1F3E9")
ax.plot([0,*m.end_s], [100,*m.retained_pct], marker="o", ms=7, lw=2.3, ls="--", color=study.accent)
for x,y in zip([0,*m.end_s], [100,*m.retained_pct]):
    ax.annotate(f"{y:.1f}%", (x,y), xytext=(0,11), textcoords="offset points",
                ha="center", color=INK, weight="bold", size=10)
ax.text(3.5, 12, "Phone", ha="center", weight="bold", size=9, color=study.accent)
ax.set(xlim=(-.4,10.55), ylim=(0,118), xticks=range(11), yticks=range(0,101,25))
ax.grid(axis="y", color="#DBE6E1")
ax.set_xlabel("Elapsed video time (seconds)", color=GREY, labelpad=8)
ax.set_ylabel("Initial playbacks retained (%)", color=GREY, labelpad=10)
finish(study, fig, "retention")
bars(study, "clicks", "The order-ahead shot drew 36 of 73 CTA clicks",
     "Observed clicks by interval   /   The highlighted interval lasts one second",
     [f"{r.start_s:g} to {r.end_s:g} s" for r in m.itertuples()], m.cta_clicks,
     "Recorded call-to-action clicks", "Case 01  •  Delivery 03  •  Different interval lengths. See moments.csv for clicks per second.",
     "number", colours=[PALE,study.accent,PALE,PALE])
