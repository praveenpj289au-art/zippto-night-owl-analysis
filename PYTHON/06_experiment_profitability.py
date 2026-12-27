
import pandas as pd
import numpy as np
from scipy import stats
from pathlib import Path
import json

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "DATASET"

# Load datasets
orders = pd.read_csv(DATA / "cleaned_orders.csv")
stores = pd.read_csv(DATA / "stores.csv")
rider = pd.read_csv(DATA / "cost_rider_by_hour.csv")
assignment = pd.read_csv(DATA / "experiment_assignment.csv")

with open(DATA / "cost_sheet.json") as f:
    costs = json.load(f)

GROSS_MARGIN = costs["gross_margin_on_goods"]
PACKAGING = costs["packaging_cost_per_order"]
FIXED_COST = costs["night_store_cost_per_store_per_night_inr"]

# Select post-launch night orders
night = orders[
    (orders["hour_band"] == "Night")
    & (
        orders["since_launch"]
        .astype(str)
        .str.lower()
        .isin(["true", "1"])
    )
].copy()

night["order_date"] = pd.to_datetime(
    night["order_date"]
).dt.normalize()

# Validate experiment assignment
assert assignment["customer_id"].is_unique

# Merge supporting datasets
night = night.merge(
    stores[["store_id", "night_enabled"]],
    on="store_id",
    how="left",
    validate="many_to_one"
)

night = night.merge(
    rider,
    on="hour",
    how="left",
    validate="many_to_one"
)

night = night.merge(
    assignment[["customer_id", "experiment_group"]],
    on="customer_id",
    how="left",
    validate="many_to_one"
)

assert night["experiment_group"].notna().all()
assert night["rider_cost_per_order"].notna().all()
assert night["night_enabled"].notna().all()

# Calculate revenue and variable costs
night["net_revenue"] = (
    GROSS_MARGIN * (night["gmv"] - night["discount"])
    + night["delivery_fee"]
)

night["packaging_cost"] = PACKAGING

night["variable_margin"] = (
    night["net_revenue"]
    - night["rider_cost_per_order"]
    - night["packaging_cost"]
)

# Calculate actual store-night order counts
night["store_night_orders"] = night.groupby(
    ["store_id", "order_date"]
)["order_id"].transform("count")

enabled = night["night_enabled"].astype(
    str
).str.lower().isin(["true", "1"])

# Allocate fixed cost by actual store-night orders
night["fixed_store_cost"] = np.where(
    enabled,
    FIXED_COST / night["store_night_orders"],
    0
)

# Validate all required store-nights
enabled_stores = stores.loc[
    stores["night_enabled"].astype(str)
    .str.lower().isin(["true", "1"]),
    "store_id"
]

dates = pd.date_range(
    "2026-09-28", "2026-11-22", freq="D"
)

expected = pd.MultiIndex.from_product(
    [enabled_stores, dates]
)

observed = pd.MultiIndex.from_frame(
    night.loc[enabled, ["store_id", "order_date"]]
    .drop_duplicates()
)

empty_nights = len(expected.difference(observed))

print("\nFIXED COST VALIDATION")
print("Expected store-nights:", len(expected))
print("Empty store-nights:", empty_nights)

assert empty_nights == 0, (
    "Empty store-nights require separate cost allocation."
)

assert np.isclose(
    night["fixed_store_cost"].sum(),
    len(expected) * FIXED_COST
)

# Calculate contribution margin
night["contribution_margin"] = (
    night["variable_margin"]
    - night["fixed_store_cost"]
)

# Experiment group summary
summary = night.groupby("experiment_group").agg(
    total_orders=("order_id", "count"),
    total_gmv=("gmv", "sum"),
    net_revenue=("net_revenue", "sum"),
    rider_cost=("rider_cost_per_order", "sum"),
    packaging_cost=("packaging_cost", "sum"),
    fixed_store_cost=("fixed_store_cost", "sum"),
    contribution_margin=("contribution_margin", "sum")
)

summary["assigned_users"] = (
    assignment.groupby("experiment_group")
    ["customer_id"].count()
)

summary["aov"] = (
    summary["total_gmv"] / summary["total_orders"]
)

summary["margin_per_order"] = (
    summary["contribution_margin"]
    / summary["total_orders"]
)

summary["margin_per_user"] = (
    summary["contribution_margin"]
    / summary["assigned_users"]
)

print("\nCORRECTED EXPERIMENT PROFITABILITY")
print(summary.round(4).to_string())

# Customer-level metrics
customer = night.groupby("customer_id").agg(
    total_orders=("order_id", "count"),
    total_gmv=("gmv", "sum"),
    total_margin=("contribution_margin", "sum")
).reset_index()

customer = assignment[
    ["customer_id", "experiment_group"]
].merge(customer, on="customer_id", how="left")

metrics = ["total_orders", "total_gmv", "total_margin"]
customer[metrics] = customer[metrics].fillna(0)

control = customer[
    customer["experiment_group"] == "control"
]

treatment = customer[
    customer["experiment_group"] == "free_delivery"
]

# Margin per assigned user: Welch's t-test
c = control["total_margin"].to_numpy()
t = treatment["total_margin"].to_numpy()

test = stats.ttest_ind(t, c, equal_var=False)

difference = t.mean() - c.mean()

v1 = t.var(ddof=1) / len(t)
v2 = c.var(ddof=1) / len(c)

se = np.sqrt(v1 + v2)

df = (v1 + v2)**2 / (
    v1**2 / (len(t) - 1)
    + v2**2 / (len(c) - 1)
)

critical = stats.t.ppf(0.975, df)

lower = difference - critical * se
upper = difference + critical * se

print("\nMARGIN PER ASSIGNED USER TEST")
print("Control mean:", round(c.mean(), 4))
print("Treatment mean:", round(t.mean(), 4))
print("Difference:", round(difference, 4))
print("P-value:", test.pvalue)
print("95% CI:", round(lower, 4), "to", round(upper, 4))

# Customer-clustered ratio tests
# Used for AOV and margin per order.
# Accounts for repeated orders from the same customer.
def ratio_test(numerator, label):

    def estimate(group):
        x = group[numerator].to_numpy()
        y = group["total_orders"].to_numpy()

        ratio = x.sum() / y.sum()

        influence = (x - ratio * y) / y.mean()

        variance = influence.var(ddof=1) / len(group)

        return ratio, variance

    c_ratio, c_var = estimate(control)
    t_ratio, t_var = estimate(treatment)

    diff = t_ratio - c_ratio
    se = np.sqrt(c_var + t_var)

    z = diff / se
    p = 2 * stats.norm.sf(abs(z))

    lower = diff - 1.96 * se
    upper = diff + 1.96 * se

    print("\n" + label)
    print("Control:", round(c_ratio, 4))
    print("Treatment:", round(t_ratio, 4))
    print("Difference:", round(diff, 4))
    print("P-value:", p)
    print("95% CI:", round(lower, 4), "to", round(upper, 4))

    return {
        "metric": label,
        "control": c_ratio,
        "treatment": t_ratio,
        "difference": diff,
        "p_value": p,
        "ci_lower": lower,
        "ci_upper": upper
    }

aov_result = ratio_test(
    "total_gmv",
    "AOV SIGNIFICANCE TEST"
)

margin_result = ratio_test(
    "total_margin",
    "MARGIN PER ORDER SIGNIFICANCE TEST"
)

# Save supporting results
summary.to_csv(
    DATA / "experiment_profitability_summary.csv"
)

customer.to_csv(
    DATA / "experiment_customer_profitability.csv",
    index=False
)

pd.DataFrame([
    {
        "metric": "Margin per assigned user",
        "control": c.mean(),
        "treatment": t.mean(),
        "difference": difference,
        "p_value": test.pvalue,
        "ci_lower": lower,
        "ci_upper": upper
    },
    aov_result,
    margin_result
]).to_csv(
    DATA / "experiment_statistical_results.csv",
    index=False
)

print("\nTOTAL FIXED COST:",
      round(night["fixed_store_cost"].sum(), 2))

print("TOTAL CONTRIBUTION MARGIN:",
      round(night["contribution_margin"].sum(), 2))

print("\nEXPERIMENT PROFITABILITY COMPLETED")
