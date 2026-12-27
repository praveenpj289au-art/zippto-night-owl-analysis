
# Zippto Night Owl – AI Judgment Report

## 1. Purpose

This report explains how artificial intelligence was used during the Zippto Night Owl analytics project, how AI-generated outputs were validated, and where human judgment was required.

## 2. AI Tools Used

- ChatGPT for Python programming assistance.
- ChatGPT for SQL query development.
- ChatGPT for Power BI DAX measures.
- ChatGPT for statistical analysis guidance.
- ChatGPT for troubleshooting and report preparation.

## 3. Where AI Helped

| Project Area | AI Contribution |
|---|---|
| Data Cleaning | Duplicate removal, timestamp conversion and missing-value handling |
| SQL Analysis | Development of queries for 12 business questions |
| Python Analysis | Experiment analysis and unit economics calculations |
| Power BI | DAX measures, dashboard design and interactive filters |
| Statistical Analysis | Hypothesis testing and confidence intervals |
| Documentation | Report preparation and business recommendations |

## 4. Where AI Was Wrong

### Issue 1: Incorrect Refund Matching

The initial AI-assisted SQL query attempted to match refund order IDs directly with delivered order IDs.

However, refund order IDs contained an additional "-R" suffix, resulting in incorrect refund calculations.

**Correction:**

The refund suffix was removed before matching refund records with their original delivered orders.

**Validation:**

The corrected SQL queries matched 10,005 refund records and produced updated net GMV and refund percentage calculations.

### Issue 2: Incorrect Fixed Cost Allocation

An earlier AI-assisted implementation allocated night store fixed costs according to the number of assigned customers in each experiment group.

This produced incorrect contribution margins under the specified store-night allocation rules.

| Metric | Initial Result (INR) | Corrected Result (INR) |
|---|---:|---:|
| Control margin per order | -13.49 | -8.31 |
| Free delivery margin per order | -28.45 | -32.91 |

**Correction:**

Fixed costs were allocated according to actual order volumes within each store-night.

**Validation:**

- Expected store-nights: 896.
- Empty store-nights: 0.
- Total fixed store cost: INR 2,060,800.
- Results were reconciled across Python, MySQL and Power BI.

### Issue 3: Unverified Numerical Suggestions

Some initial AI-generated numerical suggestions were provided before the complete dataset had been independently inspected.

These suggestions were not accepted as verified project results.

**Correction:**

Final reported metrics were based on actual Python execution outputs, MySQL query results and Power BI calculations.

## 5. Human Verification and Validation

| Validation Area | Verification Method |
|---|---|
| Raw dataset | Python data inspection |
| Duplicate removal | Before-and-after record counts |
| Refund matching | MySQL order ID validation |
| Business questions | Executed SQL queries |
| Fixed cost allocation | Store-night cost reconciliation |
| Dashboard measures | Comparison with SQL results |
| Experiment assignment | Duplicate and sample balance checks |
| Statistical significance | Python SciPy statistical tests |
| Business recommendations | Review of verified analytical findings |

## 6. Human Judgment in Business Decisions

AI assisted in identifying patterns and preparing recommendations.

However, the final business recommendations were based on validated analytical evidence.

The recommended decision was to hold full-scale expansion because:

- Night operations recorded a contribution loss of INR 631,513.43.
- Free delivery increased order frequency by 14.85%.
- Free delivery weakened allocated contribution margins.
- Customer conversion and average order value did not improve significantly.
- Promotional effectiveness declined over eight weeks.
- Bengaluru was closest to break-even.

The proposed Bengaluru pilot and its success criteria require management review before implementation.

## 7. Responsible AI Usage

- AI-generated code was executed and tested.
- Numerical claims were checked against actual analytical outputs.
- Incorrect calculations were identified and corrected.
- Statistical limitations were documented.
- Shared fixed-cost allocation was not treated as a direct estimate of incremental expansion costs.
- Database credentials must not be published in the public repository.
- Dataset sharing permissions must be verified before publication.

## 8. Conclusion

AI accelerated programming, troubleshooting, statistical analysis and documentation throughout the project.

However, AI-generated outputs were not automatically accepted as correct.

The project demonstrates the importance of combining artificial intelligence with independent validation, critical thinking, human judgment and evidence-based business decisions.
