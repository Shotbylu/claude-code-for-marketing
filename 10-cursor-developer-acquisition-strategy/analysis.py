"""Rebuild the Cursor case from the bundled, read-only SQLite files."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.core import Study
from portfolio.figures import CONTEXT, FOCUS, bars, cost_chart

study = Study(__file__, "Cursor", ["case_30"], "#1D595C", video=True)
study.skill = "Performance marketing"
costs = study.table("review_cost")
study.allocate()
src = lambda name: (f"Source: {study.folder.name} outputs/{name}.csv · case 30, Northeast and West Coast"
                    " · HackerRank exercise data")
cost_chart(study, costs, "The cheapest review in each market fails the 16% test limit",
           "Cost per first submitted review of a passing change, USD · market / ad number, 8 ads in 2 markets",
           "Cost per first submitted review of a passing change (USD)",
           "At reported costs, ad 137 clears in the Northeast and ad 135 on the West Coast. Pending reports cannot qualify.",
           source=src("review_cost"))
seg = study.segments
last = (seg[seg.eligible.eq(1)].sort_values("segment_end_ms").groupby("delivery_id", as_index=False).tail(1)
        .sort_values(["segment_end_ms", "ad_id", "region"]))
labels = [f"{x.segment_end_ms/1000:.3f} s   /   {x.region}   /   Ad {x.ad_id[3:]}" for x in last.itertuples()]
hero = [x.region == "West Coast" and x.ad_id == "ad_136" for x in last.itertuples()]
bars(study, "retention", "West Coast ad 136 kept 35.87% of plays to 10.260 s; ad 137, 23.28%",
     "Share of initial plays still watching at the last measured second, % · 8 ads, two observation windows",
     labels, last.retained_pct, "Share of initial plays still watching (%)",
     "Compare only within a window. West Coast ad 136 still failed the 16% quality check. The files run past the measured seconds.",
     "pct", colours=[FOCUS if h else CONTEXT for h in hero], left=.30, source=src("segments"))
