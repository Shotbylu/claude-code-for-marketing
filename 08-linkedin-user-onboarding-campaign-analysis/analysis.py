"""Rebuild the LinkedIn case from the bundled, read-only SQLite files."""
import re
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.core import Study
from portfolio.figures import CONTEXT, FOCUS, bars

study = Study(__file__, "LinkedIn", ["case_207"], "#0A66C2")
study.skill = "Growth marketing"
study.table("event_inventory")
activation = study.table("activation")
# The current shared ceiling is in the brief. Individual ceilings are in ad_limits.
request = study.requests.iloc[0]
terms = re.findall(r"shared cap published and effective on ([0-9-]+) (?:was|is) \$(\d+)", request.question)
shared = max((date, int(value)) for date,value in terms if date<=request.as_of)[1]
study.allocate(shared={request.case_id: shared})
src = lambda name: (f"Source: {study.folder.name} outputs/{name}.csv · case 207, scopes 1394 and 1395"
                    " · HackerRank exercise data")
labels = [f"{r.region}   /   Ad {r.ad_id[3:]}" for r in activation.itertuples()]
bars(study, "cost", "A first publication cost $5.82 in Texas and $8.15 in New York",
     "Media cost per activated organisation, USD · first verified publication, Campaign Manager sandbox",
     labels, activation.cpa_usd, "Media cost per activated organisation (USD)",
     "Reported spend divided by verified publications. The exercise records no install step.",
     colours=[FOCUS, CONTEXT], source=src("activation"))
bars(study, "activation", "Only 20.83% of New York drafts were published, versus 35.00%",
     "Verified first publications as a share of created drafts, % · separate audiences and ads",
     labels, activation.activation_pct, "Drafts reaching first verified publication (%)",
     "The regional difference cannot isolate the effect of changing the message.", "pct",
     colours=[CONTEXT, FOCUS], source=src("activation"))
