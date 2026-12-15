"""Rebuild the Ramp case from the bundled, read-only SQLite files."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.core import Study
from portfolio.figures import PASS, bars, dumbbell, fmt

study = Study(__file__, "Ramp", ["case_48", "case_250"], "#397451")
arms = study.table("arms")
study.allocate()
src = f"Source: {study.folder.name} outputs/arms.csv · case_48, case_250 · HackerRank exercise data"
control, new = arms.iloc[[0, 2]], arms.iloc[[1, 3]]
dumbbell(study, "cost", "The new opener cut cost per attended demo by 56% in both tests",
         "Cost per attended qualified demo, USD · Northeast LinkedIn feed · equal spend within each test",
         ["Test 48: opener only", "Test 250: opener + button"], list(control.cpa_usd), list(new.cpa_usd),
         "Original", "New opener", "Cost per attended qualified demo (USD)",
         foot="Bookings fell with the new opener (186 to 145, 208 to 169). Test 250 also changed the button label.",
         source=src, left=.23)
names = ["48   /   Original", "48   /   New opener", "250   /   Original", "250   /   Opener + button"]
bars(study, "quality", "All four arms stayed just under the 20% no-show limit",
     "No-shows in the reviewed cohort, % · reviewed appointments per arm",
     names, arms.guardrail_pct, "No-shows in the reviewed cohort (%)",
     "The review denominator differs from total bookings. Rates are unsettled reports (no dates).", "pct",
     colours=[PASS]*4, limit=20, limit_label="Limit 20%", source=src,
     annotations=[f"{fmt(r.guardrail_pct, 'pct')}   {r.numerator}/{r.denominator}   Pass" for r in arms.itertuples()])
