"""Rebuild the Target case from the bundled, read-only SQLite files."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.core import Study
from portfolio.figures import PALE, bars

study = Study(__file__, "Target", ["case_03", "case_36", "case_532"], "#B42836")
economics = study.table("economics")
priced = economics.dropna(subset=["per_unit_usd"])
for row in priced.itertuples():
    request = study.requests.set_index("case_id").loc[row.case_id, "question"]
    assert f"${row.per_unit_usd:.0f} for {row.ad_id}" in request.replace(" per qualifying unit for ", " for ")
study.allocate("objective_value", descending=True)
labels = [f"{r.case_id[5:]}   /   " + ("Watch" if r.ad_id == "ad_09" else "AirPods") for r in priced.itertuples()]
bars(study, "cost", "The Watch ad had the lowest cost per unit",
     "Twin Cities Instagram feed   /   Each pair has equal media spend",
     labels, priced.cpa_usd, "Media cost per net fulfilled Apple unit (USD)",
     "Cases 36 and 532  •  The reported unit count already excludes returns and cancellations.",
     colours=[study.accent if r == 1 else PALE for r in priced.cost_rank])
bars(study, "contribution", "The signed margin changes which product wins",
     "Net units × contribution per unit, less media spend   /   Separate briefs",
     labels, priced.contribution_usd, "Contribution after media (USD)",
     "Cases 36 and 532  •  Offer credits are included in the unit terms. Other operating costs are unknown.",
     colours=[study.accent if r == 1 else PALE for r in priced.contribution_rank])
