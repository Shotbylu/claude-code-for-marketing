"""Rebuild the Cursor case from the bundled, read-only SQLite files."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.core import Study
from portfolio.figures import cost_chart, retention

study = Study(__file__, "Cursor", ["case_30"], "#1D595C", video=True)
costs = study.table("review_cost")
study.allocate()
cost_chart(study, costs, "The lowest cost fails in both markets",
           "Market and ad number   /   The starter-test failure ceiling is 16%",
           "Cost per first submitted review of a passing change (USD)",
           "Case 30  •  At reported costs, ad 137 clears in the Northeast and ad 135 leads on the West Coast.")
retention(study, "The two videos have different observation windows",
          "Market, ad number and last measured second   /   Compare within each window",
          "Case 30  •  The files continue beyond the observed intervals. Use passing reviews to decide where to scale.")
