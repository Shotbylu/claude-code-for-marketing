"""Rebuild the Starbucks case from the bundled, read-only SQLite files."""
import math
from pathlib import Path
import sys

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.core import Study
from portfolio.figures import CONTEXT, FOCUS, bars, line_moment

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

src = f"Source: {study.folder.name} outputs/moments.csv · case_01 · delivery_03 · HackerRank exercise data"
# Only the four measured boundaries are plotted, so every point is a reported count.
line_moment(study, "retention", "490 of 1,180 playbacks ended before the phone shot at 3 s",
            "Playbacks still running, count · Seattle pickup video · measured boundaries at 0, 3, 4, 7.8 and 10.005 s",
            [0, *m.end_s], [m.playbacks_at_start.iloc[0], *m.playbacks_at_end], (3, 4),
            "Phone shot: 36 of 73 clicks", "Elapsed video time (seconds)", "Playbacks still running",
            "Straight lines join the four measured segments. Per-second values between them are estimates (seconds.csv).",
            kind="number", label_at=[3, 4, 7.8], source=src, left=.085)
bars(study, "clicks", "The order-ahead shot drew 36 of 73 CTA clicks",
     "Recorded call-to-action clicks by measured interval · intervals differ in length, so the rate is shown too",
     [f"{r.start_s:g} to {r.end_s:g} s" + ("   order-ahead shot" if r.start_s == 3 else "") for r in m.itertuples()],
     m.cta_clicks, "Recorded call-to-action clicks",
     "Clicks cluster in the 3 to 4 s shot. The data show timing, not what caused the clicks.",
     "number", colours=[FOCUS if r.start_s == 3 else CONTEXT for r in m.itertuples()], source=src, left=.27,
     annotations=[f"{r.cta_clicks:g} clicks   {r.clicks_per_second:.2f}/s" for r in m.itertuples()])
