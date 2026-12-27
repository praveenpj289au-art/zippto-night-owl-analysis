import pandas as pd
import numpy as np
from scipy.stats import ttest_ind, chi2_contingency, t
from pathlib import Path

# Dataset location
path = Path(__file__).resolve().parent.parent
dataset = path / "DATASET"

# Load datasets
orders = pd.read_csv(dataset / "cleaned_orders.csv")
experiment = pd.read_csv(dataset / "experiment_assignment.csv")

# Filter night orders since launch
night = orders[
    (orders["hour_band"] == "Night") &
    (orders["since_launch"].astype(str).str.lower().isin(["1", "true"]))
].copy()

# Validate experiment assignments
assert experiment["customer_id"].is_unique
assert set(experiment["experiment_group"]) == {
    "control", "free_delivery"
}

# Check experiment group balance
print("\nEXPERIMENT GROUP BALANCE")

group_counts = experiment["experiment_group"].value_counts()
print(group_counts)

chi2, balance_p, _, _ = chi2_contingency(
    [group_counts.values, [21000, 21000]]
)

# Sample ratio mismatch test
from scipy.stats import chisquare

_, srm_p = chisquare(group_counts.values)

print("Sample ratio p-value:", round(srm_p, 6))

# Calculate night orders per customer
customer_orders = night.groupby("customer_id").agg(
    night_orders=("order_id", "count"),
    total_gmv=("gmv", "sum")
).reset_index()

# Include customers with zero orders
data = experiment.merge(
    customer_orders,
    on="customer_id",
    how="left"
)

data[["night_orders", "total_gmv"]] = (
    data[["night_orders", "total_gmv"]].fillna(0)
)

data["converted"] = (data["night_orders"] > 0).astype(int)

# Experiment summary
summary = data.groupby("experiment_group").agg(
    assigned_users=("customer_id", "count"),
    converted_users=("converted", "sum"),
    total_night_orders=("night_orders", "sum"),
    orders_per_user=("night_orders", "mean"),
    total_gmv=("total_gmv", "sum")
)

summary["conversion_rate"] = (
    summary["converted_users"] /
    summary["assigned_users"] * 100
)

summary["aov"] = (
    summary["total_gmv"] /
    summary["total_night_orders"]
)

print("\nEXPERIMENT SUMMARY")
print(summary.round(4).to_string())

# Control and treatment groups
control = data.loc[
    data["experiment_group"] == "control",
    "night_orders"
]

treatment = data.loc[
    data["experiment_group"] == "free_delivery",
    "night_orders"
]

# Percentage lift
lift = (
    (treatment.mean() / control.mean()) - 1
) * 100

# Welch's t-test
statistic, p_value = ttest_ind(
    treatment,
    control,
    equal_var=False
)

# 95% confidence interval for mean difference
difference = treatment.mean() - control.mean()

v1 = treatment.var(ddof=1) / len(treatment)
v2 = control.var(ddof=1) / len(control)

se = np.sqrt(v1 + v2)

df = (v1 + v2)**2 / (
    v1**2 / (len(treatment) - 1) +
    v2**2 / (len(control) - 1)
)

critical = t.ppf(0.975, df)

lower = difference - critical * se
upper = difference + critical * se

print("\nSTATISTICAL ANALYSIS")
print("Control mean:", round(control.mean(), 4))
print("Treatment mean:", round(treatment.mean(), 4))
print("Percentage lift:", round(lift, 2))
print("T-statistic:", round(statistic, 4))
print("P-value:", f"{p_value:.8g}")
print("95% Confidence Interval:",
      round(lower, 4), "to", round(upper, 4))

if p_value < 0.05:
    print("Result: Statistically Significant")
else:
    print("Result: Not Statistically Significant")

# Save results
summary.to_csv(dataset / "experiment_summary.csv")

data.to_csv(
    dataset / "experiment_customer_metrics.csv",
    index=False
)

print("\nEXPERIMENT ANALYSIS COMPLETED")