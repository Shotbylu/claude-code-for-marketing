"""Check the published tables, case decisions and source-data conventions offline."""
import csv
import json
import math
from pathlib import Path
import re
import sqlite3

import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
# Exercise studies have a spend plan; real client work (study 11) has no source databases to check.
FOLDERS = sorted(p for p in ROOT.glob("[0-9][0-9]-*") if (p / "outputs" / "plan.csv").is_file())
assert len(FOLDERS) == 10


def table(number, name):
    return pd.read_csv(FOLDERS[number-1] / "outputs" / f"{name}.csv")


def close(left, right):
    assert math.isclose(left, right, rel_tol=1e-6, abs_tol=1e-6), (left, right)


def source_checks():
    db = sqlite3.connect(":memory:", uri=True)
    for f in DATA.glob("*.sqlite"):
        db.execute(f"ATTACH DATABASE ? AS src_{f.stem}", (f.as_uri()+"?mode=ro",))
    # The null-date caveat must be reviewed if the source snapshot changes.
    for name, value in [("outcome_reports", "count"), ("secondary_reports", "numerator")]:
        assert not db.execute(f"SELECT 1 FROM {name} WHERE {value} IS NOT NULL "
                              "AND settles_on IS NOT NULL LIMIT 1").fetchone()
    # Check the whole ten-brand coverage separately from the chosen deliveries.
    brands = [table(i, "results").brand.iloc[0] for i in range(1, 11)]
    coverage = db.execute("""SELECT brand, COUNT(*) FROM video_segment_metrics
        JOIN delivery_report USING (delivery_id) JOIN ads USING (ad_id)
        WHERE brand IN (?,?,?,?,?,?,?,?,?,?) GROUP BY brand""", brands)
    assert dict(coverage) == {"Starbucks":64, "Samsung":44, "Cursor":44}
    return db


def check_reports(db, rows):
    assert rows.delivery_id.is_unique
    for r in rows.itertuples():
        # Independent lookups protect against fan-out, leakage and wrong event names.
        spend, = db.execute("SELECT spend_usd FROM delivery_report WHERE delivery_id=?",
                            (r.delivery_id,)).fetchone()
        close(spend, r.spend_usd)
        report = db.execute("""SELECT report_id, count, settles_on FROM outcome_reports
            WHERE delivery_id=? AND stage='outcome' AND event=? AND reported_on<=?
            ORDER BY reported_on DESC, report_id DESC LIMIT 1""",
            (r.delivery_id, r.success_event, r.as_of)).fetchone()
        assert r.outcome_id == report[0]
        if report[2] and report[2] > r.as_of:
            assert pd.isna(r.reported_outcomes) and r.outcome_status=="pending"
        else:
            close(r.reported_outcomes, report[1])
        assert pd.isna(r.confirmed_outcomes) and pd.isna(r.confirmed_cpa_usd)
        if pd.isna(r.reported_outcomes) or r.reported_outcomes==0:
            assert pd.isna(r.cpa_usd)
        else:
            close(r.cpa_usd, spend/r.reported_outcomes)
        review = db.execute("""SELECT report_id,numerator,denominator,settles_on FROM secondary_reports
            WHERE delivery_id=? AND metric=? AND reported_on<=?
            ORDER BY reported_on DESC,report_id DESC LIMIT 1""",
            (r.delivery_id, r.secondary_metric, r.as_of)).fetchone()
        assert r.guardrail_id == review[0]
        if review[1] is None or not review[2] or (review[3] and review[3]>r.as_of):
            assert pd.isna(r.guardrail_pct) and pd.isna(r.passes)
        else:
            rate = 100 * review[1] / review[2]
            close(r.guardrail_pct, rate)
            assert r.secondary_operator=="<=" and r.passes == (rate<=r.secondary_limit_pct)
        if r.cost_rank==1 and r.passes==0:
            assert r.cheapest_fails==1


def check_plan(rows, plan, examples):
    assert not plan.duplicated(["case_id","scope_id"]).any()
    assert set(plan.case_id)==set(rows.case_id)
    for case, parts in plan.groupby("case_id"):
        first = parts.iloc[0]
        close(parts.conditional_usd.sum()+first.case_balance_usd, first.budget_usd)
        close(parts.strict_usd.sum()+first.strict_balance_usd, first.budget_usd)
        assert first.case_balance_usd >= 0 and (parts.strict_usd==0).all()
        if pd.notna(first.shared_cap_usd):
            assert parts.conditional_usd.sum() <= first.shared_cap_usd
        for p in parts.itertuples():
            row = rows[(rows.scope_id==p.scope_id) & (rows.ad_id==p.ad_id)].iloc[0]
            assert row.eligible and row.reported_decision=="clears" and row.passes==1
            assert p.conditional_usd <= row.scope_cap_usd
            if pd.notna(row.ad_cap_usd):
                assert p.conditional_usd <= row.ad_cap_usd
            if pd.notna(row.remaining_capacity):
                assert p.conditional_usd/row.cpa_usd <= row.remaining_capacity
        if case in examples:
            expected = {(v["scope"]["scope_id"],v["ad_variant_id"]):v["allocation_usd"]
                        for v in json.loads(examples[case]["allocations_json"])}
            assert expected=={(v.scope_id,v.ad_id):v.conditional_usd for v in parts.itertuples()}
            close(first.case_balance_usd, float(examples[case]["unallocated_budget_usd"]))


def check_findings():
    assert table(1, "arms").demos.tolist()==[44,100,33,75]
    assert table(2, "economics").contribution_usd.dropna().tolist()==[4819.36,4259.36,3058.44,3538.44]
    assert table(3, "headroom").scope_room_usd.tolist()==[0,3]
    assert table(4, "moments").cta_clicks.tolist()==[14,36,15,8]
    close(table(4, "seconds").cta_clicks.sum(),73)
    assert table(5, "placement_review").query("delivery_id=='delivery_20'").eligible.iloc[0]==0
    assert table(6, "audit").finding.tolist()[::2]==["final zero after review","await review"]
    assert table(7, "funnel").iloc[0][["views","clicks","bookings","drives"]].tolist()==[46376,962,294,89]
    assert table(8, "plan").conditional_usd.tolist()==[70,35]
    assert not table(8, "event_inventory").event.str.contains("install").any()
    audit = table(9, "reconciliation")
    assert audit.stacked_snapshots.sum()==212 and audit.reported_outcomes.sum()==120
    close(audit.spend_usd.sum(),777.76)
    close(audit.repeated_spend_usd.sum(),1944.4)
    assert table(10, "plan").ad_id.tolist()==["ad_135","ad_137"]
    for i in [3,4,10]:
        segments = table(i,"segments")
        assert all((DATA / file).is_file() for file in segments.media_path)
        assert (segments.segment_end_ms<=1000*segments.file_seconds+1).all()


def check_client_and_report():
    """The live dashboard covers exercise records only. The real case stays separate."""
    client = ROOT / "11-b2b-training-lead-generation"
    src = pd.read_csv(client / "campaign.csv").iloc[0]
    result = pd.read_csv(client / "outputs/results.csv").iloc[0]
    assert (src.leads, src.cpl_zar, src.months, src.conversion_lift_pct) == (85, 340, 3, 18)
    close(src.leads * src.cpl_zar, result.implied_spend_zar)
    close(round(src.leads / src.months, 2), result.mean_leads_per_month)
    assert len(list((client / "outputs").glob("*.png"))) == 2
    export = pd.read_csv(ROOT / "dashboard/portfolio_results.csv")
    assert len(export) == 113 and export.case_id.nunique() == 14 and export.brand.nunique() == 10
    for i in range(1, 11):
        part = export[export.study==i]
        raw = table(i, "results")
        assert len(part)==len(raw) and set(part.brand)==set(raw.brand)
        close(part.spend_usd.sum(), raw.spend_usd.sum())
        close(part.clicks.sum(), raw.clicks.sum())
        close(part.planned_budget_usd.sum(), table(i, "plan").conditional_usd.sum())
    assert not export.loc[export.decision != "clears","planned_budget_usd"].any()
    assert (ROOT / "walkthrough/starbucks.mp4").stat().st_size > 100000
    for name in ("CV", "Portfolio"):
        assert (ROOT / f"resources/Lungelo-Sibisi-{name}.pdf").read_bytes().startswith(b"%PDF-")


def main():
    db = source_checks()
    with (DATA/"sample_output.csv").open(encoding="utf-8") as f:
        examples={row["case_id"]:row for row in csv.DictReader(f)}
    decisions = set()
    for i, project in enumerate(FOLDERS,1):
        assert project.name.startswith(f"{i:02d}-")
        for name in ("README.md","CASE_STUDY.md","analysis.py","queries.sql"):
            assert (project/name).is_file()
        charts=list((project/"outputs").glob("*.png"))
        assert len(charts)>=2 and all(f.read_bytes().startswith(b"\x89PNG") for f in charts)
        rows = table(i, "results")
        check_reports(db,rows)
        check_plan(rows,table(i,"plan"),examples)
        decisions.update(rows.case_id)
    for doc in [ROOT/"README.md", *ROOT.glob("*/*.md")]:
        if doc.parent.name == "launch-kit":
            continue
        for href in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
            if "://" not in href and not href.startswith("#"):
                assert (doc.parent/href.split("#")[0]).exists(), (doc,href)
    check_findings()
    check_client_and_report()
    print(f"Passed {len(FOLDERS)} exercises, one client case, dashboard export, {len(decisions)} requests, "
          f"{len(decisions.intersection(examples))} worked allocation checks and all local links.")


if __name__=="__main__":
    main()
