import csv
import json
from pathlib import Path


def load_outputs(approved, rejected, out_dir):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    fields = ["claim_id", "patient_id", "patient_name", "test_code", "cost", "date", "clinic", "insurance_tier", "insurer_pays", "patient_pays"]
    with (out_dir / "approved_claims.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(approved)
    with (out_dir / "rejected_claims.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["claim_id", "clinic", "reason"])
        writer.writerows(rejected)
    payouts = {}
    for claim in approved:
        clinic = claim["clinic"]
        payouts[clinic] = payouts.get(clinic, 0.0) + claim["insurer_pays"]
    payouts = {clinic: round(value, 2) for clinic, value in payouts.items()}
    summary = {"total_approved": len(approved), "total_rejected": len(rejected),
               "unique_patients_served": len({c["patient_id"] for c in approved}),
               "unique_tests_performed": sorted({c["test_code"] for c in approved}),
               "insurer_payout_by_clinic": payouts,
               "total_insurer_payout": round(sum(payouts.values()), 2)}
    with (out_dir / "clinic_summary.json").open("w", encoding="utf-8") as file:
        json.dump(summary, file, indent=2)
    return summary
