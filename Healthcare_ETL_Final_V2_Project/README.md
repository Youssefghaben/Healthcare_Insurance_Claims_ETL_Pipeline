# Healthcare Claims ETL Pipeline

A Python-based **Extract, Transform, Load (ETL)** capstone project for the NileCare Health Insurance workflow to process medical claims submitted by Cairo and Fayoum clinics, check eligibility and claim quality, calculate insurer and patient shares, and export results for review.



## ETL workflow

1. **Extract:** `load_policies(json_path)` reads the policy JSON and returns active patient tiers, coverage rates, and the claim limit. `extract_claims(raw_dir)` combines sorted `clinic_*.csv` files and adds a clinic label.
2. **Transform:** `transform_claims()` uses cleaning and validation helpers, applies the required rejection priority, deduplicates eligible claims across clinics, and calculates two-decimal payments.
3. **Load:** `load_outputs()` writes approved and rejected claims to CSV and aggregates the clinic summary into JSON.
4. **Orchestrate:** `run_pipeline(base_dir)` connects these stages and returns the summary.

## Team responsibilities

The following describes each member's **assigned contribution and the module represented in the integrated project**. It does not imply that every member independently authored every line of the final integrated version.

| Member | Role | Contribution |
|---|---|---|
| **Member 1: Essam Sayed** |  Organized the project structure and combined the stages in `healthcare_etl.py` using `run_pipeline(base_dir)`. Responsible for coordinating integration, execution, and final submission. |
| **Member 2: Youssef Yasser** | Developed `extraction.py`: reads insurance policy JSON, identifies active policies and coverage tiers, discovers clinic CSV files, and adds clinic names to extracted rows. |
| **Member 3: Mohamed Atef** | Developed `cleaning.py`: `clean_name()`, `clean_code()`, `parse_positive_cost()`, `validate_patient()`, `validate_max_cost()`, and `create_claim_key()`. |
| **Member 4: Mohamed Hussein** | Developed `transformation.py`: enforces validation priority, handles duplicate claims, builds approved/rejected records, and calculates insurer/patient payments. |
| **Member 5: Somaia Mohamed** | Developed `loading.py`: exports approved/rejected CSVs, calculates unique patient/test counts and insurer payouts, writes `clinic_summary.json`, and supports testing. |

## Repository structure

```text
healthcare-claims-etl/
├── data/
│   └── raw/
│       ├── clinic_cairo.csv
│       ├── clinic_fayoum.csv
│       └── insurance_policies.json
├── output/
│   ├── approved_claims.csv
│   ├── rejected_claims.csv
│   └── clinic_summary.json
├── cleaning.py
├── extraction.py
├── transformation.py
├── loading.py
├── healthcare_etl.py
├── test_pipeline.py
├── CHANGELOG.md
└── README.md
```

## Input data

Clinic CSV headers: `claim_id,patient_id,patient_name,test_code,cost,date`.

The included V2 dataset contains **40 claims**: 20 Cairo records and 20 Fayoum records. The insurance configuration provides three tiers:

| Tier | Insurer coverage | Patient share |
|---|---:|---:|
| GOLD | 90% | 10% |
| SILVER | 75% | 25% |
| BASIC | 50% | 50% |

Maximum claim cost: **3,000.00**, read from the policy JSON.

## Validation rules

Each claim receives the **first applicable rejection reason**, in this order:

1. No active insurance: `uninsured or inactive policy`
2. Invalid or non-positive cost: `invalid or non-positive cost`
3. Cost exceeds the configured maximum: `exceeds max limit (3000.0)` for this dataset
4. Duplicate `(patient_id, test_code, date)` after normalization: `duplicate claim for same test and date`




## Output descriptions

- `approved_claims.csv`: approved claims, normalized fields, insurance tier, insurer payment, and patient payment.
- `rejected_claims.csv`: `claim_id`, `clinic`, and the first rejection `reason`.
- `clinic_summary.json`: approved/rejected counts, unique approved patients/tests, per-clinic insurer payouts, and total payout.

