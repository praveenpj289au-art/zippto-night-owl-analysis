import pandas as pd
from pathlib import Path

path = Path(__file__).resolve().parent.parent
dataset = path / "DATASET"
reports = path / "reports"

reports.mkdir(exist_ok=True)

# Load datasets
raw = pd.read_csv(dataset / "orders.csv")
clean = pd.read_csv(dataset / "cleaned_orders.csv")
refunds = pd.read_csv(dataset / "cleaned_refunds.csv")
cleaning = pd.read_csv(dataset / "cleaning_summary.csv")

# Before and after comparison
quality = pd.DataFrame({
    "Metric": [
        "Total rows",
        "Exact duplicate rows",
        "Duplicate order IDs",
        "Missing order IDs",
        "Missing customer IDs",
        "Missing city values",
        "Missing promo codes",
        "Missing delivered minutes",
        "Unique cities",
        "Test orders"
    ],
    "Before Cleaning": [
        len(raw),
        raw.duplicated().sum(),
        raw["order_id"].duplicated().sum(),
        raw["order_id"].isna().sum(),
        raw["customer_id"].isna().sum(),
        raw["city"].isna().sum(),
        raw["promo_code"].isna().sum(),
        raw["delivered_minutes"].isna().sum(),
        raw["city"].nunique(),
        raw["is_test"].astype(str).str.lower()
        .isin(["true", "1"]).sum()
    ],
    "After Cleaning": [
        len(clean),
        clean.duplicated().sum(),
        clean["order_id"].duplicated().sum(),
        clean["order_id"].isna().sum(),
        clean["customer_id"].isna().sum(),
        clean["city"].isna().sum(),
        clean["promo_code"].isna().sum(),
        clean["delivered_minutes"].isna().sum(),
        clean["city"].nunique(),
        clean["is_test"].astype(str).str.lower()
        .isin(["true", "1"]).sum()
    ]
})

print("\nDATA QUALITY BEFORE AND AFTER")
print(quality.to_string(index=False))

print("\nCLEANING AUDIT SUMMARY")
print(cleaning.to_string(index=False))

print("\nFINAL DATASET VALIDATION")
print("Raw rows:", len(raw))
print("Cleaned delivered orders:", len(clean))
print("Refund rows retained:", len(refunds))
print("Total retained rows:", len(clean) + len(refunds))

removed = len(raw) - len(clean) - len(refunds)

print("Total rows removed:", removed)

# Validate refund links
refund_ids = refunds["order_id"].astype(str).str.replace(
    r"-R$", "", regex=True
)

matched = refund_ids.isin(clean["order_id"].astype(str))

print("Matched refund rows:", matched.sum())
print("Unmatched refund rows:", (~matched).sum())

print("\nCLEANED ORDER STATUS")
print(clean["status"].value_counts())

# Save reports
quality.to_csv(
    reports / "data_quality_report.csv",
    index=False
)

cleaning.to_csv(
    reports / "cleaning_audit_summary.csv",
    index=False
)

print("\nDATA QUALITY REPORT COMPLETED")