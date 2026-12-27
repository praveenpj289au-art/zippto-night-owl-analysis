import pandas as pd
import json
from pathlib import Path

path = Path(__file__).resolve().parent.parent
dataset = path / "DATASET"

# Load datasets
orders = pd.read_csv(dataset / "cleaned_orders.csv")
stores = pd.read_csv(dataset / "stores.csv")
rider = pd.read_csv(dataset / "cost_rider_by_hour.csv")

with open(dataset / "cost_sheet.json") as file:
    costs = json.load(file)

# Filter orders since launch
orders = orders[
    orders["since_launch"].astype(str).str.lower().isin(
        ["1", "true"]
    )
].copy()

# Join rider costs
orders = orders.merge(
    rider,
    on="hour",
    how="left",
    validate="many_to_one"
)

assert orders["rider_cost_per_order"].notna().all()

# Calculate revenue and costs
orders["net_revenue"] = (
    costs["gross_margin_on_goods"]
    * (orders["gmv"] - orders["discount"])
    + orders["delivery_fee"]
)

orders["packaging_cost"] = (
    costs["packaging_cost_per_order"]
)

orders["variable_margin"] = (
    orders["net_revenue"]
    - orders["rider_cost_per_order"]
    - orders["packaging_cost"]
)

# Identify night-enabled stores
enabled = stores[
    stores["night_enabled"].astype(str).str.lower().isin(
        ["1", "true", "yes"]
    )
].copy()

enabled = enabled.drop_duplicates("store_id")

# Calculate fixed costs by city
fixed_cost = enabled.groupby("city").size() * 56 * (
    costs["night_store_cost_per_store_per_night_inr"]
)

# Group by city and hour band
summary = orders.groupby(
    ["city", "hour_band"]
).agg(
    total_orders=("order_id", "count"),
    total_gmv=("gmv", "sum"),
    total_discount=("discount", "sum"),
    delivery_fee=("delivery_fee", "sum"),
    net_revenue=("net_revenue", "sum"),
    rider_cost=("rider_cost_per_order", "sum"),
    packaging_cost=("packaging_cost", "sum"),
    variable_margin=("variable_margin", "sum")
).reset_index()

# Include fixed costs even if a city has no night orders
night_rows = pd.DataFrame({
    "city": fixed_cost.index,
    "hour_band": "Night"
})

summary = summary.merge(
    night_rows,
    on=["city", "hour_band"],
    how="outer"
).fillna(0)

summary["fixed_store_cost"] = 0.0

mask = summary["hour_band"] == "Night"

summary.loc[mask, "fixed_store_cost"] = (
    summary.loc[mask, "city"]
    .map(fixed_cost)
    .fillna(0)
)

# Calculate contribution margin
summary["total_cost"] = (
    summary["rider_cost"]
    + summary["packaging_cost"]
    + summary["fixed_store_cost"]
)

summary["contribution_margin"] = (
    summary["net_revenue"]
    - summary["total_cost"]
)

summary["margin_per_order"] = (
    summary["contribution_margin"]
    / summary["total_orders"].replace(0, float("nan"))
)

summary["aov"] = (
    summary["total_gmv"]
    / summary["total_orders"].replace(0, float("nan"))
)

summary = summary.sort_values(
    ["city", "hour_band"]
)

print("\nCITY AND HOUR BAND UNIT ECONOMICS")
print(summary.round(2).to_string(index=False))

print("\nNIGHT PROFITABILITY RANKING")

ranking = summary[
    summary["hour_band"] == "Night"
].sort_values("margin_per_order")

print(ranking[
    ["city", "total_orders",
     "contribution_margin", "margin_per_order"]
].round(2).to_string(index=False))

print("\nTOTAL FIXED STORE COST")
print(summary["fixed_store_cost"].sum())

# Save results
summary.to_csv(
    dataset / "unit_economics.csv",
    index=False
)

print("\nUNIT ECONOMICS COMPLETED")