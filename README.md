# Zippto Night Owl – Data Analytics Project

## Project Overview

This project evaluates the operational performance, customer behavior, profitability and free delivery experiment of Zippto's Night Owl delivery service.

## Project Information

- Author: Ponnam Praveen
- Competition: India AI Open – Round 2
- Role: Data Analyst
- Dataset Period: 3 August – 22 November 2026
- Launch Date: 28 September 2026
- Night Hours: 00:00–04:00 IST
- Cities: Bengaluru, Mumbai, Gurugram and Hyderabad

## Tools and Technologies

Python, Pandas, NumPy, SciPy, Matplotlib, MySQL, SQL, Power BI, DAX, VS Code and GitHub.

## Data Cleaning Summary

| Metric | Count |
|---|---:|
| Raw records | 340,249 |
| Duplicate records removed | 3,702 |
| Test records removed | 900 |
| Cancelled records excluded | 8,661 |
| Cleaned delivered orders | 316,981 |
| Refund records retained | 10,005 |
| Raw UTC records | 102,224 |

## Key Business Findings

| Metric | Result |
|---|---:|
| Total delivered orders | 316,981 |
| Post-launch orders | 173,726 |
| Night orders | 29,343 |
| Night order share | 16.89% |
| Day AOV | INR 575.30 |
| Night AOV | INR 475.08 |
| Day on-time delivery | 66.58% |
| Night on-time delivery | 80.31% |
| Night repeat customer rate | 85.72% |
| Day refunded GMV percentage | 1.81% |
| Night refunded GMV percentage | 2.72% |
| Day margin per order | INR 97.17 |
| Night margin per order | INR -21.52 |
| Total night contribution loss | INR 631,513.43 |

Except for total delivered orders, these metrics refer to the post-launch period.

## City-Wise Night Profitability

| City | Night Orders | Margin per Order (INR) |
|---|---:|---:|
| Bengaluru | 10,070 | -1.77 |
| Mumbai | 8,973 | -9.41 |
| Gurugram | 5,239 | -50.65 |
| Hyderabad | 5,061 | -52.14 |

## Free Delivery Experiment

| Metric | Control | Free Delivery |
|---|---:|---:|
| Assigned customers | 20,902 | 21,098 |
| Night orders | 13,589 | 15,754 |
| Conversion rate | 21.18% | 21.53% |
| Orders per assigned user | 0.6501 | 0.7467 |
| Average order value | 474.54 | 475.54 |
| Margin per order | -8.31 | -32.91 |

### Statistical Findings

- Order frequency increased significantly by 14.85%.
- Customer conversion and AOV improvements were not statistically significant.
- Allocated contribution margins deteriorated significantly under the stated cost allocation assumptions.
- Promotional lift declined from 36.57% in Week 1 to -0.03% in Week 8, suggesting a potential novelty effect.
- Allocated margins are not direct estimates of incremental expansion costs.

## Power BI Dashboard

The dashboard includes six KPI cards, city-wise profitability, weekly experiment trends, interactive filters and drill-down functionality.

### Dashboard Screenshots

- [Overall Dashboard](SCREENSHOTS/01_overall_dashboard.png)
- [Night Dashboard](SCREENSHOTS/02_night_dashboard.png)
- [Control Group](SCREENSHOTS/03_control_group.png)
- [Free Delivery Group](SCREENSHOTS/04_free_delivery_group.png)
- [Drill Down](SCREENSHOTS/05_drill_down.png)
- [Data Model](SCREENSHOTS/06_data_model.png)
- [Weekly Experiment Lift](SCREENSHOTS/weekly_experiment_lift.png)

### Live Dashboard Link

https://app.powerbi.com/view?r=eyJrIjoiNmQyYzI0MjAtZWZkZC00MTMxLTk3YjMtYjA2ZWEyNzg3N2FkIiwidCI6IjZiYWI3NzY1LWMzODctNGQwZC05YmU3LTdmNTY3OTI1MTU5NCIsImMiOjEwfQ%3D%3D

## Project Reports

- [Data Quality Report](reports/01_data_quality_report.md)
- [Business Questions and Answers](reports/02_business_questions_answers.md)
- [Experiment Analysis Report](reports/03_experiment_analysis_report.md)
- [CFO Decision Memo](reports/04_cfo_decision_memo.pdf)
- [AI Judgment Report](reports/05_ai_judgment_report.md)

## Project Structure

- DATASET/ — Raw and processed datasets
- PYTHON/ — Python analysis scripts
- SQL/ — Database setup and business queries
- POWERBI/ — Power BI dashboard
- SCREENSHOTS/ — Dashboard screenshots and charts
- reports/ — Project documentation

## Reproducing the Analysis

1. Obtain the authorized dataset.
2. Place the dataset files in the DATASET folder.
3. Install the required Python libraries.
4. Run data inspection and cleaning scripts.
5. Configure MySQL and import cleaned data.
6. Execute SQL business analysis queries.
7. Run experiment and unit economics scripts.
8. Configure the Power BI dashboard data sources.

Database credentials must be configured locally. Dataset and dashboard files may be excluded from the public repository until sharing permissions are confirmed.

## Business Recommendation

HOLD full-scale Night Owl expansion and MODIFY the free delivery strategy.

Prioritize a controlled profitability-focused pilot in Bengaluru. Evaluate targeted discounts, minimum order values and operating cost optimization before expanding.

## Responsible AI Usage

ChatGPT assisted with Python, SQL, Power BI, statistical analysis and documentation.

AI-generated calculations were validated against actual analytical outputs. Incorrect calculations were corrected and statistical limitations were documented.

## Author

**Ponnam Praveen**

Data Analyst