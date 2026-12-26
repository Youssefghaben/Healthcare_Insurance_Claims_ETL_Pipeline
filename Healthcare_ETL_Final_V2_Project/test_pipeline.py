import csv
from pathlib import Path
from healthcare_etl import run_pipeline


def test_pipeline():
    base = Path(__file__).resolve().parent
    summary = run_pipeline(base)
    assert summary["total_approved"] + summary["total_rejected"] == 40
    assert summary["total_insurer_payout"] >= 0
    with (base / "output" / "approved_claims.csv").open(newline="", encoding="utf-8") as file:
        approved = list(csv.DictReader(file))
    with (base / "output" / "rejected_claims.csv").open(newline="", encoding="utf-8") as file:
        rejected = list(csv.DictReader(file))
    assert len(approved) == summary["total_approved"]
    assert len(rejected) == summary["total_rejected"]
    assert run_pipeline(base) == summary
    print("Pipeline tests passed")


def test_included_v2_data():
    from healthcare_etl import run_pipeline
    base = Path(__file__).resolve().parent
    summary = run_pipeline(base)
    assert summary["total_approved"] == 23
    assert summary["total_rejected"] == 17
    assert summary["total_insurer_payout"] == 9733.0
    with (base / "output" / "rejected_claims.csv").open(newline="", encoding="utf-8") as file:
        rejected = list(csv.DictReader(file))
    assert len(rejected) == 17
    assert {row["reason"] for row in rejected} == {
        "uninsured or inactive policy", "invalid or non-positive cost",
        "exceeds max limit (3000.0)", "duplicate claim for same test and date"
    }
    print("Included V2 dataset tests passed")


if __name__ == "__main__":
    test_pipeline()
    test_included_v2_data()
