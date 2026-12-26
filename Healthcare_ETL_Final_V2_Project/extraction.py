import csv
import json
from pathlib import Path
from cleaning import clean_code


def load_policies(json_path):
    json_path = Path(json_path)
    try:
        with json_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError as exc:
        raise FileNotFoundError(f"Policy file not found: {json_path}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError("Invalid JSON format in insurance policy file") from exc
    active_tiers = {}
    for policy in data["policies"]:
        if policy["active"] is True:
            active_tiers[clean_code(policy["patient_id"])] = clean_code(policy["tier"])
    rates = {clean_code(k): float(v) for k, v in data["coverage_rates"].items()}
    return active_tiers, rates, float(data["max_claim_limit"])


def extract_claims(raw_dir):
    raw_dir = Path(raw_dir)
    paths = sorted(raw_dir.glob("clinic_*.csv"))
    if not paths:
        raise FileNotFoundError(f"No clinic CSV files found in {raw_dir}")
    rows = []
    required = {"claim_id", "patient_id", "patient_name", "test_code", "cost", "date"}
    for path in paths:
        clinic = path.stem.removeprefix("clinic_").split("-")[0].title()
        with path.open("r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            if not required.issubset(reader.fieldnames or []):
                raise ValueError(f"Missing columns in {path.name}")
            for row in reader:
                row["clinic"] = clinic
                rows.append(row)
    return rows
