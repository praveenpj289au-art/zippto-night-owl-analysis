import pandas as pd
import numpy as np
from pathlib import Path
from scipy.stats import ttest_ind, t

path = Path(__file__).resolve().parent.parent
dataset = path / "DATASET"

orders = pd.read_csv(dataset / "cleaned_orders.csv")
experiment = pd.read_csv(dataset / "experiment_assignment.csv")
metrics = pd.read_csv(dataset / "experiment_customer_metrics.csv")

# Validate experiment assignments
print("\nEXPERIMENT ASSIGNMENT VALIDATION")

print("Total assigned users:", len(experiment))
print("Unique users:", experiment["customer_id"].nunique())
print("Duplicate assignments:",
      experiment["customer_id"].duplicated().sum())

print("\nAssignment dates:")
print(experiment["assigned_at"].value_counts())

# Validate pre-launch customer balance
pre = orders[
    ~orders["since_launch"].astype(str).str.lower()
    .isin(["1", "true"])
]

history = pre.groupby("customer_id").agg(
    previous_orders=("order_id", "count"),
    previous_gmv=("gmv", "sum")
).reset_index()

balance = experiment.merge(
    history,
    on="customer_id",
    how="left"
)

balance[["previous_orders", "previous_gmv"]] = (
    balance[["previous_orders", "previous_gmv"]]
    .fillna(0)
)

print("\nPRE-LAUNCH GROUP BALANCE")

print(balance.groupby("experiment_group")[
    ["previous_orders", "previous_gmv"]
].mean().round(4))

for column in ["previous_orders", "previous_gmv"]:

    control = balance.loc[
        balance["experiment_group"] == "control",
        column
    ]

    treatment = balance.loc[
        balance["experiment_group"] == "free_delivery",
        column
    ]

    stat, p = ttest_ind(
        treatment, control, equal_var=False
    )

    print(column, "p-value:", p)

# Conversion rate significance
metrics["converted"] = (
    metrics["night_orders"] > 0
).astype(int)

control = metrics.loc[
    metrics["experiment_group"] == "control",
    "converted"
]

treatment = metrics.loc[
    metrics["experiment_group"] == "free_delivery",
    "converted"
]

stat, p = ttest_ind(
    treatment, control, equal_var=False
)

difference = treatment.mean() - control.mean()

v1 = treatment.var(ddof=1) / len(treatment)
v2 = control.var(ddof=1) / len(control)

se = np.sqrt(v1 + v2)

df = (v1 + v2)**2 / (
    v1**2 / (len(treatment) - 1)
    + v2**2 / (len(control) - 1)
)

critical = t.ppf(0.975, df)

lower = difference - critical * se
upper = difference + critical * se

print("\nCONVERSION SIGNIFICANCE")
print("Control conversion:", control.mean() * 100)
print("Treatment conversion:", treatment.mean() * 100)
print("Difference (percentage points):", difference * 100)
print("P-value:", p)
print("95% CI:", lower * 100, "to", upper * 100)

# Validate date coverage
orders["order_date"] = pd.to_datetime(
    orders["order_date"]
)

print("\nDATASET DATE COVERAGE")
print("Start date:", orders["order_date"].min())
print("End date:", orders["order_date"].max())

post = orders[
    orders["since_launch"].astype(str).str.lower()
    .isin(["1", "true"])
].copy()

post["week"] = (
    (post["order_date"] - pd.Timestamp("2026-09-28"))
    .dt.days // 7
) + 1

print("\nDAYS AVAILABLE PER LAUNCH WEEK")
print(post.groupby("week")["order_date"].nunique())

print("\nEXPERIMENT VALIDATION COMPLETED")