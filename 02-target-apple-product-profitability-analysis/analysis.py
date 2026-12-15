"""Rebuild the Target case from the bundled, read-only SQLite files."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.core import Study
from portfolio.figures import CONTEXT, FOCUS, bars, dumbbell

study = Study(__file__, "Target", ["case_03", "case_36", "case_532"], "#B42836")
economics = study.table("economics")
priced = economics.dropna(subset=["per_unit_usd"])
for row in priced.itertuples():
    request = study.requests.set_index("case_id").loc[row.case_id, "question"]
    assert f"${row.per_unit_usd:.0f} for {row.ad_id}" in request.replace(" per qualifying unit for ", " for ")
study.allocate("objective_value", descending=True)
src = f"Source: {study.folder.name} outputs/economics.csv · case_36, case_532 · HackerRank exercise data"
watch = priced.ad_id.eq("ad_09")
labels = [f"Case {r.case_id[5:]}   /   " + (f"Watch  (ad 09)" if r.ad_id == "ad_09" else "AirPods  (ad 11)")
          for r in priced.itertuples()]
bars(study, "cost", "Watch cost the least per unit in both briefs: $4.79 and $5.26",
     "Media cost per net fulfilled Apple unit, USD · Twin Cities Instagram feed · equal media spend per case",
     labels, priced.cpa_usd, "Media cost per net fulfilled Apple unit (USD)",
     "All four passed the 6% late-gift limit. Net units already exclude returns and cancellations.",
     colours=[FOCUS if w else CONTEXT for w in watch], source=src, left=.25)
w, a = priced[watch].set_index("case_id"), priced[~watch].set_index("case_id")
dumbbell(study, "contribution", "The $18 Watch margin flips the winner to AirPods; at $22, Watch wins",
         "Net units × margin per unit, less media spend, USD · AirPods margin $25 in both briefs",
         [f"Case {c[5:]}   (Watch margin ${w.per_unit_usd[c]:.0f})" for c in w.index],
         list(w.contribution_usd), list(a.contribution_usd.loc[w.index]), "Watch", "AirPods",
         "Contribution after media (USD)",
         foot="Offer credits are in the unit terms. Other operating costs are unknown, so this is not profit.",
         source=src, left=.25)
