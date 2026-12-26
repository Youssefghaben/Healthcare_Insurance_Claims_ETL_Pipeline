from pathlib import Path
from cleaning import clean_name, clean_code, parse_positive_cost
from extraction import load_policies, extract_claims
from transformation import transform_claims
from loading import load_outputs


def run_pipeline(base_dir):
    base_dir = Path(base_dir)
    raw_dir = base_dir / "data" / "raw"
    active_tiers, coverage_rates, max_limit = load_policies(raw_dir / "insurance_policies.json")
    raw_rows = extract_claims(raw_dir)
    approved, rejected = transform_claims(raw_rows, active_tiers, coverage_rates, max_limit)
    assert len(approved) + len(rejected) == len(raw_rows)
    return load_outputs(approved, rejected, base_dir / "output")


def main():
    assert clean_name("  ahmed   hassan ") == "Ahmed Hassan"
    assert clean_code(" cbc ") == "CBC"
    assert parse_positive_cost("250.50") == 250.5
    assert parse_positive_cost("-10") is None
    assert parse_positive_cost("abc") is None
    summary = run_pipeline(Path(__file__).resolve().parent)
    print(summary)
    print("All ETL pipeline tests passed!")


if __name__ == "__main__":
    main()
