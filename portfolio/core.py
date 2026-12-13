"""Load source records, run a project's SQL and write auditable tables."""
from pathlib import Path
import sqlite3
import struct

import pandas as pd

LIB = Path(__file__).resolve().parent
DATA = LIB.parent / "data"


def execute(db, path):
    db.executescript(path.read_text(encoding="utf-8"))


def video_seconds(path):
    """Read movie duration from the supplied ISO BMFF movie header."""
    data = path.read_bytes()
    pos = data.index(b"mvhd") + 4
    version = data[pos]
    tick, length = struct.unpack_from(">IQ" if version else ">II", data, pos + (20 if version else 12))
    return length / tick


class Study:
    def __init__(self, script, brand, cases, accent, video=False):
        self.folder = Path(script).resolve().parent
        self.out = self.folder / "outputs"
        self.out.mkdir(exist_ok=True)
        self.brand, self.cases, self.accent = brand, cases, accent
        self.db = sqlite3.connect(":memory:", uri=True)
        for source in sorted(DATA.glob("*.sqlite")):
            if not source.stem.isidentifier():
                raise ValueError(source.name)
            self.db.execute(f'ATTACH DATABASE ? AS "src_{source.stem}"',
                            (source.as_uri() + "?mode=ro",))
        requests = pd.concat([pd.read_csv(DATA / name) for name in
                              ("marketing_requests.csv", "sample_marketing_requests.csv")])
        selected = requests.set_index("case_id", verify_integrity=True).loc[list(cases)].reset_index()
        selected["brand"] = brand
        selected.to_sql("requests", self.db, index=False)
        self.requests = selected
        execute(self.db, LIB / "base.sql")
        self.rows = self.read("SELECT * FROM scores ORDER BY case_id, scope_id, cost_rank, ad_id")
        if set(self.rows.case_id) != set(cases) or self.rows.duplicated(["scope_id", "ad_id"]).any():
            raise ValueError("Expected one delivery per chosen scope and ad. Check the input grain.")
        if self.rows.delivery_id.duplicated().any():
            raise ValueError("A join repeated a delivery.")
        if video:
            execute(self.db, LIB / "video.sql")
            segments = self.read("SELECT * FROM segments ORDER BY delivery_id, segment_start_ms")
            duration = {file: video_seconds(DATA / file) for file in segments.media_path.unique()}
            segments["file_seconds"] = segments.media_path.map(duration)
            if (segments.segment_end_ms > segments.file_seconds*1000 + 1).any():
                raise ValueError("Reported segment extends beyond the supplied video.")
            self.save("segments", segments)
            self.segments = segments
        execute(self.db, self.folder / "queries.sql")
        self.save("results", self.rows)

    def read(self, sql):
        return pd.read_sql_query(sql, self.db)

    def save(self, name, df):
        df.to_csv(self.out / f"{name}.csv", index=False, float_format="%.8g", lineterminator="\n")
        return df

    def table(self, name):
        return self.save(name, self.read(f'SELECT * FROM "{name}"'))

    def allocate(self, order="cpa_usd", shared=None, descending=False):
        """Indicative plan only. Use full precision, one selected ad per scope.

        remaining_capacity is a count, not currency. Cap the indicative spend
        at that many outcomes at historical cost. This is an estimate, not a
        guarantee of inventory. A separate strict column requires dated proof.
        """
        shared = shared or {}
        results = []
        for case_id, group in self.read("SELECT * FROM options").groupby("case_id"):
            budget = float(group.budget_usd.iloc[0])
            pool = min(budget, shared.get(case_id, budget))
            winners = (group.loc[group.reported_decision.eq("clears") & group[order].notna()]
                       .sort_values([order, "ad_id"], ascending=[not descending, True])
                       .drop_duplicates("scope_id"))
            start = len(results)
            for r in winners.itertuples():
                capacity = r.remaining_capacity*r.cpa_usd if pd.notna(r.remaining_capacity) else None
                bounds = [pool, r.scope_cap_usd, r.ad_cap_usd, capacity]
                amount = min(v for v in bounds if pd.notna(v))
                amount = int(amount * 100 + 1e-8) / 100
                pool = round(pool - amount, 2)
                dated = r.outcome_status == r.guardrail_status == "confirmed"
                results.append(dict(case_id=case_id, region=r.region, scope_id=r.scope_id, ad_id=r.ad_id,
                                    budget_usd=budget, shared_cap_usd=shared.get(case_id),
                                    scope_cap_usd=r.scope_cap_usd, ad_cap_usd=r.ad_cap_usd,
                                    remaining_capacity=r.remaining_capacity, capacity_estimate_usd=capacity,
                                    conditional_usd=amount, strict_usd=amount if dated else 0,
                                    cost_usd=r.cpa_usd, guardrail_pct=r.guardrail_pct))
            plan = results[start:]
            if not plan:
                raise ValueError(f"No eligible option for {case_id}")
            balance = round(budget - sum(r["conditional_usd"] for r in plan), 2)
            for row in plan:
                row["strict_balance_usd"] = round(budget - sum(r["strict_usd"] for r in plan), 2)
                row["case_balance_usd"] = balance  # Repeat for reference, never sum across placements.
        return self.save("plan", pd.DataFrame(results))
