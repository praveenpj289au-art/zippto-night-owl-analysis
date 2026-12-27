
# Zippto Night Owl – Business Questions and Answers

## 1. Analysis Overview

This report presents the results of 12 business questions using cleaned Zippto Night Owl delivery data and MySQL.

The objective is to evaluate customer demand, delivery performance, operational profitability and the effectiveness of the free delivery experiment.

## 2. Analysis Definitions

- Night hours: 00:00–04:00 IST (04:00 excluded)
- Launch date: 28 September 2026
- Analysis period: 16 weeks
- Only cleaned delivered orders are included.
- Refund transactions are handled separately.
- Net GMV is gross GMV less linked refunded GMV.
- All monetary values are in INR.

## 3. Business Questions and Answers

### Q1. Total Delivered Orders

| Metric | Value |
|---|---:|
| Total delivered orders | 316,981 |

**Insight:** Zippto completed 316,981 delivered orders across the 16-week analysis period.

### Q2. Net GMV by City Since Launch

| Rank | City | Net GMV (INR) |
|---:|---|---:|
| 1 | Bengaluru | 32,123,771.74 |
| 2 | Mumbai | 29,164,027.49 |
| 3 | Gurugram | 17,017,372.66 |
| 4 | Hyderabad | 16,815,852.52 |


**Insight:** Bengaluru generated the highest net GMV, followed by Mumbai.

### Q3. Night Order Share Since Launch

| Metric | Value |
|---|---:|
| Total orders | 173,726 |
| Day orders | 144,383 |
| Night orders | 29,343 |
| Night order share | 16.89% |

**Insight:** Night orders account for approximately 17% of post-launch delivered orders.

### Q4. Average Order Value

| Hour Band | AOV (INR) |
|---|---:|
| Day | 575.30 |
| Night | 475.08 |

**Insight:** Night orders have a lower average order value than day orders.

### Q5. On-Time Delivery Rate

| Hour Band | On-Time Delivery |
|---|---:|
| Day | 66.58% |
| Night | 80.31% |

**Insight:** Night delivery performance is better by 13.73 percentage points.

### Q6. Contribution Margin per Order

| Hour Band | Margin per Order (INR) |
|---|---:|
| Day | 97.17 |
| Night | -21.52 |

Contribution margin is calculated using net revenue less rider costs, packaging costs and applicable night-store operating costs.

**Insight:** Night operations are loss-making despite better on-time delivery performance.

### Q7. City-Level Night Contribution Margin

| City | Margin per Order (INR) |
|---|---:|
| Bengaluru | -1.77 |
| Mumbai | -9.41 |
| Gurugram | -50.65 |
| Hyderabad | -52.14 |

**Insight:** Hyderabad has the most negative night contribution margin, while Bengaluru is closest to break-even.

### Q8. Night Repeat Customer Rate

| Metric | Value |
|---|---:|
| Unique night customers | 8,968 |
| Repeat night customers | 7,687 |
| Repeat customer rate | 85.72% |

A repeat night customer is defined as a customer who placed at least two delivered night orders during the post-launch period.

**Insight:** A high proportion of night customers placed multiple night orders.

### Q9. Refunded GMV Percentage

| Hour Band | Refunded GMV (INR) | Refund Rate |
|---|---:|---:|
| Day | 1,503,782.75 | 1.81% |
| Night | 378,998.28 | 2.72% |

Refund rate is calculated as refunded GMV divided by gross GMV, expressed as a percentage.

**Insight:** Night orders have a higher refunded GMV percentage than day orders.

### Q10. Duplicate Records Removed

| Duplicate Type | Count |
|---|---:|
| Exact duplicates | 1,133 |
| Additional duplicates | 2,569 |
| Total duplicates removed | 3,702 |

**Insight:** Duplicate removal improves the reliability of order counts and financial calculations.

### Q11. Raw UTC Timestamp Records

| Metric | Value |
|---|---:|
| Raw UTC timestamp records | 102,224 |

Mixed timestamp formats were standardized to Indian Standard Time (IST).

**Insight:** Timestamp standardization ensures consistent day and night classification.

### Q12. Experiment Orders per Assigned User

| Metric | Control | Free Delivery |
|---|---:|---:|
| Assigned users | 20,902 | 21,098 |
| Night orders | 13,589 | 15,754 |
| Orders per assigned user | 0.6501 | 0.7467 |

Relative lift: approximately 14.85%.

All assigned customers, including customers who placed zero orders, are included in the denominator.

**Insight:** Free delivery increased night-order frequency per assigned customer.

## 4. Key Business Findings

- Night orders represent 16.89% of post-launch orders.
- Night delivery has better on-time performance.
- Night orders have lower average order values.
- Night operations generate negative contribution margins.
- Hyderabad has the weakest night profitability.
- Bengaluru is closest to night-time break-even.
- Night customers demonstrate strong repeat-order behavior.
- Night orders have a higher refunded GMV percentage.
- Free delivery increases order frequency.

## 5. SQL Queries and Supporting Evidence

The SQL queries used to calculate and validate the business answers are available in the following project files:

- [Business Analysis SQL](../SQL/02_business_analysis.sql)
- [Fixed Cost Validation SQL](../SQL/03_fixed_cost_validation.sql)

## 6. Business Recommendations

- Prioritize profitability improvements before expanding night operations.
- Investigate high operating losses in Hyderabad and Gurugram.
- Optimize rider and store operating costs.
- Investigate the higher night-time refunded GMV percentage.
- Evaluate targeted promotional strategies instead of unrestricted free delivery.
- Continue monitoring customer demand and delivery performance.

## 7. Conclusion

Night Owl demonstrates customer demand, strong repeat-order behavior and better on-time delivery performance.

However, negative contribution margins indicate that operating costs and promotional strategies require further optimization.

The business should prioritize sustainable unit economics before expanding Night Owl operations.
