"""Rebuild the Samsung case from the bundled, read-only SQLite files."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.core import Study
from portfolio.figures import CONTEXT, FOCUS, bars, cost_chart

study = Study(__file__, "Samsung", ["case_10"], "#194CAF", video=True)
acquisition = study.table("acquisition")
plan = study.allocate()
study.save("headroom", plan.assign(scope_room_usd=plan.scope_cap_usd - plan.conditional_usd))
cost_chart(study, acquisition, "The cheapest ad in each state breaks the 8% return limit",
           "Cost per retained Fold8 switcher order, USD · market and ad number · 8% return limit applied per state",
           "Cost per retained Fold8 switcher order (USD)",
           "Ad 43 (California) and ad 45 (Texas) return reviews were still Pending, so their cost cannot settle the choice.",
           source=f"Source: {study.folder.name} outputs/acquisition.csv · case_10 · HackerRank exercise data")
seg = study.segments
last = (seg[seg.eligible.eq(1)].sort_values("segment_end_ms").groupby("delivery_id", as_index=False).tail(1)
        .sort_values(["segment_end_ms", "ad_id", "region"]))
bars(study, "retention", "Ad 41 kept 57.76% in California and 51.30% in Texas at 4.963 s",
     "Share of initial plays still watching at the last measured second, % · 8 eligible deliveries",
     [f"{x.region}   /   {x.ad_id[3:]}   /   {x.segment_end_ms/1000:.3f}s" for x in last.itertuples()],
     last.retained_pct, "Share of initial plays still watching (%)",
     "Compare bars only within one window: ads 42 and 45 were measured to 7.799 s. Both videos run 15.019 s.",
     "pct", colours=[FOCUS if x == "ad_41" else CONTEXT for x in last.ad_id], left=.33,
     source=f"Source: {study.folder.name} outputs/segments.csv · case_10 · HackerRank exercise data")
