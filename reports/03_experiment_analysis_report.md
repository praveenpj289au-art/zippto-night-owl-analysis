
# Zippto Night Owl – Experiment Analysis Report

## 1. Experiment Overview

The objective of this experiment is to evaluate the impact of free delivery on night-time customer ordering behavior, revenue and operational profitability.

The experiment compares two customer groups:

- Control Group: Standard delivery pricing.
- Treatment Group: Free delivery promotion.

The analysis includes delivered night orders from 28 September 2026 onward, between 00:00 and 04:00 IST.

## 2. Experiment Objectives

- Evaluate customer conversion rates.
- Measure night orders per assigned customer.
- Compare average order values.
- Evaluate contribution margins.
- Test statistical significance.
- Assess the sustainability of the free delivery promotion.


## 3. Randomization and Sample Balance

| Metric | Control | Free Delivery |
|---|---:|---:|
| Assigned customers | 20,902 | 21,098 |
| Assignment percentage | 49.77% | 50.23% |

### Assignment Validation

| Metric | Result |
|---|---:|
| Total assigned customers | 42,000 |
| Unique assigned customers | 42,000 |
| Duplicate assignments | 0 |
| Assignment date | 28 September 2026 |
| Sample ratio mismatch p-value | 0.338879 |

The sample ratio mismatch p-value is greater than 0.05, indicating no statistically significant deviation from the expected 50:50 assignment ratio.

### Pre-Launch Group Balance

| Metric | Control | Free Delivery | P-value |
|---|---:|---:|---:|
| Previous orders per customer | 3.4141 | 3.4076 | 0.825681 |
| Previous GMV per customer (INR) | 1,972.9106 | 1,961.7794 | 0.533723 |

Both p-values are greater than 0.05.

No statistically significant differences were detected in pre-launch order frequency or GMV between the experiment groups.

These results support the comparability of the groups on the measured characteristics, although they do not prove balance across every possible customer characteristic.

### Dataset Coverage

- Dataset start date: 3 August 2026.
- Dataset end date: 22 November 2026.
- Post-launch analysis period: 8 weeks.
- All eight post-launch weeks contain seven days of data.

The experiment assignment and date coverage checks were successfully completed.

### Supporting Evidence

- [Experiment Validation Python Script](../PYTHON/09_experiment_validation.py)


## 4. Experiment Performance

| Metric | Control | Free Delivery |
|---|---:|---:|
| Assigned customers | 20,902 | 21,098 |
| Converted customers | 4,426 | 4,542 |
| Conversion rate | 21.18% | 21.53% |
| Total night orders | 13,589 | 15,754 |
| Orders per assigned user | 0.6501 | 0.7467 |
| Gross GMV (INR) | 6,448,561.05 | 7,491,593.21 |
| Average order value (INR) | 474.54 | 475.54 |
| Contribution margin per order (INR) | -8.31 | -32.91 |

Contribution margin values are based on the dashboard's store-night cost allocation.


## 5. Customer Conversion Analysis

| Metric | Control | Free Delivery |
|---|---:|---:|
| Assigned customers | 20,902 | 21,098 |
| Converted customers | 4,426 | 4,542 |
| Conversion rate | 21.1750% | 21.5281% |

### Conversion Significance Test

| Statistical Metric | Result |
|---|---:|
| Absolute difference | 0.3531 percentage points |
| Significance level | 0.05 |
| P-value | 0.377278 |
| 95% confidence interval | -0.4307 to 1.1369 percentage points |
| Statistical significance | Not Significant |

### Interpretation

The free delivery group achieved a slightly higher conversion rate than the control group.

However, the p-value is greater than 0.05, and the 95% confidence interval includes zero.

Therefore, there is insufficient statistical evidence to conclude that free delivery increased customer conversion.

The experiment demonstrated a statistically significant improvement in order frequency, but not in customer conversion.

### Business Insight

The results suggest that free delivery primarily increased ordering frequency rather than producing a clearly detectable increase in customer conversion.


## 6. Order Frequency Analysis

Control orders per assigned user: 0.6501.

Free delivery orders per assigned user: 0.7467.

Relative lift: 14.85%.

The free delivery group generated higher night-order frequency per assigned customer.

All assigned customers, including customers who placed zero orders, are included in the analysis.


## 7. Average Order Value Analysis

| Metric | Control | Free Delivery |
|---|---:|---:|
| Average order value (INR) | 474.5427 | 475.5359 |

### AOV Statistical Significance

| Statistical Metric | Result |
|---|---:|
| Absolute difference (INR) | 0.9932 |
| Significance level | 0.05 |
| P-value | 0.708119 |
| 95% confidence interval (INR) | -4.2066 to 6.1930 |
| Statistical significance | Not Significant |

A customer-level ratio test using the delta method was performed to account for repeated orders from the same customer.

The p-value is greater than 0.05, and the confidence interval includes zero.

Therefore, there is insufficient statistical evidence that free delivery increased average order value.

### Business Interpretation

Free delivery increased order frequency but did not produce a statistically significant improvement in average order value.


## 8. Statistical Significance

A Welch's independent two-sample t-test was performed on night-order counts per assigned customer.

### Hypotheses

- Null hypothesis (H0): There is no difference in mean night-order frequency between the two groups.
- Alternative hypothesis (H1): There is a difference in mean night-order frequency between the two groups.

| Statistical Metric | Result |
|---|---:|
| Significance level | 0.05 |
| T-statistic | 6.3914 |
| P-value | 1.660975e-10 |
| Relative lift | 14.85% |
| 95% confidence interval for absolute difference | 0.0670 to 0.1262 |

The p-value is below 0.05, and the confidence interval excludes zero.

Therefore, the null hypothesis is rejected.

The free delivery experiment produced a statistically significant increase in night orders per assigned customer.



## 9. Profitability Analysis

| Metric | Control | Free Delivery |
|---|---:|---:|
| Total orders | 13,589 | 15,754 |
| Net revenue (INR) | 1,725,602.99 | 1,610,978.58 |
| Rider cost (INR) | 788,162.00 | 913,732.00 |
| Packaging cost (INR) | 95,123.00 | 110,278.00 |
| Fixed cost (INR) | 955,309.48 | 1,105,490.53 |
| Total contribution margin (INR) | -112,991.48 | -518,521.94 |
| Contribution margin per order (INR) | -8.3149 | -32.9137 |
| Contribution margin per assigned user (INR) | -5.4058 | -24.5768 |

### Fixed Cost Validation

| Metric | Result |
|---|---:|
| Night-enabled stores | 16 |
| Post-launch nights | 56 |
| Expected store-nights | 896 |
| Empty store-nights | 0 |
| Total fixed cost (INR) | 2,060,800.00 |
| Total contribution loss (INR) | 631,513.43 |

Fixed costs were allocated according to actual order volumes within each store-night.

The profitability results were validated across Python, MySQL and Power BI, with a negligible INR 0.01 rounding difference.

### Margin per Assigned User Statistical Test

| Statistical Metric | Result |
|---|---:|
| Control mean (INR) | -5.4058 |
| Treatment mean (INR) | -24.5768 |
| Difference (INR) | -19.1711 |
| P-value | 4.880993e-174 |
| 95% confidence interval (INR) | -20.5000 to -17.8421 |
| Statistical significance | Significant |

Welch's independent two-sample t-test was performed using customer-level contribution margins, including customers with zero orders.

### Margin per Order Statistical Test

| Statistical Metric | Result |
|---|---:|
| Control margin (INR) | -8.3149 |
| Treatment margin (INR) | -32.9137 |
| Difference (INR) | -24.5987 |
| P-value | 6.341779e-207 |
| 95% confidence interval (INR) | -26.1694 to -23.0281 |
| Statistical significance | Significant |

A customer-level ratio test using the delta method was performed to account for repeated customer orders.

Both profitability tests produced p-values below 0.05, and their confidence intervals exclude zero.

The results indicate significantly weaker allocated contribution margins for the free delivery group.

### Business Interpretation

Although free delivery increased night-order frequency by 14.85%, it reduced contribution margin per order by approximately INR 24.60.

The promotion generated additional demand but did not generate sustainable profitability under the observed cost structure.

### Statistical Limitation

The profitability tests are conditional on the observed store-night fixed-cost allocation. Shared store-night costs may introduce dependencies between customers.

These results should not be interpreted as a direct estimate of the incremental cost of expanding night operations.

### Supporting Evidence

- [Experiment Profitability Python Script](../PYTHON/06_experiment_profitability.py)
- [Experiment Profitability SQL](../SQL/04_experiment_profitability.sql)
- [Profitability Summary](../DATASET/experiment_profitability_summary.csv)
- [Statistical Results](../DATASET/experiment_statistical_results.csv)



## 10. Weekly Experiment and Novelty Analysis

Weekly experiment analysis was conducted to evaluate the sustainability of the free delivery promotion across eight post-launch weeks.

### Weekly Experiment Results

| Week | Control Orders | Free Delivery Orders | Control Orders per User | Free Delivery Orders per User | Relative Lift |
|---:|---:|---:|---:|---:|---:|
| 1 | 1,659 | 2,287 | 0.0794 | 0.1084 | 36.5735% |
| 2 | 1,649 | 2,117 | 0.0789 | 0.1003 | 27.1882% |
| 3 | 1,779 | 2,012 | 0.0851 | 0.0954 | 12.0466% |
| 4 | 1,652 | 1,908 | 0.0790 | 0.0904 | 14.4234% |
| 5 | 1,675 | 1,863 | 0.0801 | 0.0883 | 10.1906% |
| 6 | 1,703 | 1,934 | 0.0815 | 0.0917 | 12.5093% |
| 7 | 1,711 | 1,856 | 0.0819 | 0.0880 | 7.4668% |
| 8 | 1,761 | 1,777 | 0.0843 | 0.0842 | -0.0289% |

### Novelty Effect Findings

- Week 1 recorded the highest promotional lift of 36.57%.
- Week 2 recorded a reduced lift of 27.19%.
- Promotional effectiveness generally declined over subsequent weeks.
- By Week 8, the lift had decreased to approximately -0.03%.
- The overall decline was approximately 36.60 percentage points.

### Business Interpretation

The free delivery promotion generated strong initial customer engagement. However, its effectiveness gradually declined during the experiment.

This pattern suggests a novelty effect, where customers initially respond strongly to a new promotion but the additional ordering activity decreases over time.

The weekly trend is descriptive evidence of a novelty effect. A separate statistical trend test would be required to establish its significance.

### Recommendation

The business should avoid permanent unrestricted free delivery based solely on initial promotional performance.

Targeted promotions, minimum order value requirements and alternative delivery incentives should be evaluated to improve long-term profitability.

### Supporting Evidence

- [Weekly Experiment Analysis Python Script](../PYTHON/05_weekly_analysis.py)
- [Weekly Experiment Results](../DATASET/weekly_experiment_analysis.csv)
- [Weekly Experiment Lift Chart](../SCREENSHOTS/weekly_experiment_lift.png)



## 11. Key Experiment Findings

- The experiment includes 42,000 assigned customers.
- No duplicate experiment assignments were detected.
- No significant sample ratio mismatch was detected.
- Pre-launch customer behavior was comparable across the measured characteristics.
- Free delivery increased order frequency by 14.85%.
- The order-frequency improvement is statistically significant.
- Customer conversion increased by 0.3531 percentage points, but the improvement was not statistically significant.
- Average order value showed no statistically significant difference.
- Free delivery reduced allocated contribution margin per order by INR 24.60.
- The profitability difference was statistically significant under the stated cost allocation assumptions.
- Total night contribution loss was INR 631,513.43.
- Promotional lift declined from 36.57% in Week 1 to approximately -0.03% in Week 8.
- The weekly pattern suggests a potential novelty effect.
- Higher order volume does not necessarily translate into higher profitability.


## 12. Business Recommendations

- Avoid immediate expansion of unrestricted free delivery.
- Evaluate targeted promotions for selected customers.
- Consider minimum order value requirements.
- Monitor contribution margin alongside order frequency.
- Test alternative delivery discounts.
- Review weekly performance to identify promotional novelty effects.
- Conduct additional profitability and statistical validation.

## 13. Supporting Files

- [Experiment Analysis Python Script](../PYTHON/04_experiment_analysis.py)
- [Weekly Analysis Python Script](../PYTHON/05_weekly_analysis.py)
- [Business Analysis SQL](../SQL/02_business_analysis.sql)
- [Fixed Cost Validation SQL](../SQL/03_fixed_cost_validation.sql)

## 14. Conclusion

The free delivery experiment demonstrates a statistically significant improvement in night-order frequency.

However, the treatment group recorded weaker contribution margins than the control group.

The recommended strategy is to optimize promotional costs and conduct targeted experiments before expanding free delivery across all customers.

Long-term business decisions should prioritize sustainable profitability alongside customer demand.
