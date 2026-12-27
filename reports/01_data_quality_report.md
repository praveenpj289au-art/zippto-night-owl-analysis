# Zippto Night Owl – Data Quality Report

## 1. Project Overview

This project analyzes Zippto's Night Owl delivery operations
across Bengaluru, Mumbai, Gurugram and Hyderabad.

The objective of data cleaning is to ensure accurate,
consistent and reliable business analysis.

## 2. Dataset Overview

- Raw order records: 340,249
- Original order columns: 15
- Analysis period: 16 weeks
- Night Owl launch date: 28 September 2026
- Night operating hours: 00:00–04:00 IST

## 3. Data Cleaning Summary

| Cleaning Activity | Record Count |
|---|---:|
| Original records | 340,249 |
| Exact duplicates removed | 1,133 |
| Additional duplicates removed | 2,569 |
| Total duplicates removed | 3,702 |
| Raw UTC timestamp records | 102,224 |
| City spellings corrected | 102,281 |
| Test records removed | 900 |
| Missing promo codes labelled | 277,075 |
| Cancelled orders excluded | 8,661 |
| Refund records retained separately | 10,005 |
| Final delivered orders | 316,981 |

## 4. Data Cleaning Methods

### Duplicate Removal

Exact duplicate records and additional duplicate order
records were identified and removed.

### Timestamp Standardization

Mixed timestamp formats were standardized to Indian
Standard Time (IST) for consistent time-based analysis.

### City Name Standardization

Inconsistent city spellings were standardized across
the four operating cities.

### Test and Cancelled Orders

Test records and cancelled orders were excluded from
the delivered-order analysis.

### Missing Values

Missing promotional codes were labelled for consistent
reporting.

### Refund Handling

Refund transactions were retained separately as negative
transactions and linked to their original order IDs
for refund-adjusted GMV analysis.

## 5. Before and After Reconciliation

Raw records: 340,249

Less total duplicates: 3,702

Less test records: 900

Less cancelled records: 8,661

Remaining records: 326,986

Less separately retained refund records: 10,005

Final delivered orders: 316,981

The record counts reconcile without any unexplained
difference.

## 6. Cleaned Orders by City

| City | Delivered Orders |
|---|---:|
| Bengaluru | 107,135 |
| Mumbai | 97,030 |
| Gurugram | 56,772 |
| Hyderabad | 56,044 |
| Total | 316,981 |

## 7. Data Quality Validation

- Record counts reconciled before and after cleaning.
- Duplicate records were removed.
- Timestamp formats were standardized.
- City names were standardized.
- Test and cancelled orders were excluded.
- Refund transactions were retained separately.
- Cleaned data was imported into MySQL.
- Key dashboard metrics were cross-checked using SQL.

## 8. Supporting Files

- PYTHON/01_data_inspection.py
- PYTHON/02_data_cleaning.py
- PYTHON/08_data_quality_report.py
- DATASET/cleaned_orders.csv
- DATASET/cleaned_refunds.csv
- DATASET/cleaning_summary.csv
- reports/cleaning_audit_summary.csv
- reports/data_quality_report.csv

## 9. Conclusion

The cleaning process produced 316,981 delivered orders
and 10,005 separately retained refund records.

The reconciled dataset provides a consistent foundation
for business analysis, experiment evaluation, unit
economics and Power BI reporting.
