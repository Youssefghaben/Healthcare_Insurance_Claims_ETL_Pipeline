from cleaning import clean_name, clean_code, parse_positive_cost, validate_patient, validate_max_cost, create_claim_key


def transform_claims(raw_rows, active_tiers, coverage_rates, max_limit):
    approved, rejected = [], []
    seen = set()
    for row in raw_rows:
        patient_id = clean_code(row["patient_id"])
        claim_id = clean_code(row["claim_id"])
        clinic = row["clinic"]
        if not validate_patient(patient_id, active_tiers):
            rejected.append((claim_id, clinic, "uninsured or inactive policy"))
            continue
        cost = parse_positive_cost(row["cost"])
        if cost is None:
            rejected.append((claim_id, clinic, "invalid or non-positive cost"))
            continue
        if not validate_max_cost(cost, max_limit):
            rejected.append((claim_id, clinic, f"exceeds max limit ({max_limit})"))
            continue
        key = create_claim_key(patient_id, row["test_code"], row["date"])
        if key in seen:
            rejected.append((claim_id, clinic, "duplicate claim for same test and date"))
            continue
        seen.add(key)
        tier = active_tiers[patient_id]
        insurer_pays = round(cost * coverage_rates[tier], 2)
        patient_pays = round(cost - insurer_pays, 2)
        approved.append({"claim_id": claim_id, "patient_id": patient_id,
                         "patient_name": clean_name(row["patient_name"]),
                         "test_code": clean_code(row["test_code"]),
                         "cost": cost, "date": row["date"], "clinic": clinic,
                         "insurance_tier": tier, "insurer_pays": insurer_pays,
                         "patient_pays": patient_pays})
    return approved, rejected
