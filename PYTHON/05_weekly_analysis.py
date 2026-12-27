import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

path = Path(__file__).resolve().parent.parent
dataset = path / "DATASET"

orders = pd.read_csv(dataset / "cleaned_orders.csv")
experiment = pd.read_csv(dataset / "experiment_assignment.csv")

night = orders[
    (orders["hour_band"] == "Night") &
    (orders["since_launch"].astype(str).str.lower().isin(["1", "true"]))
].copy()

night["order_date"] = pd.to_datetime(night["order_date"])

launch_date = pd.Timestamp("2026-09-28")

night["week"] = (
    (night["order_date"] - launch_date).dt.days // 7
) + 1

night = night.merge(
    experiment[["customer_id", "experiment_group"]],
    on="customer_id",
    how="inner",
    validate="many_to_one"
)

group_sizes = experiment["experiment_group"].value_counts()

weekly = night.groupby(
    ["week", "experiment_group"]
).size().unstack(fill_value=0)

weekly = weekly.reindex(
    range(1, int(weekly.index.max()) + 1),
    fill_value=0
)

weekly["control_orders_per_user"] = (
    weekly["control"] / group_sizes["control"]
)

weekly["treatment_orders_per_user"] = (
    weekly["free_delivery"] / group_sizes["free_delivery"]
)

weekly["lift_percentage"] = (
    weekly["treatment_orders_per_user"] /
    weekly["control_orders_per_user"].replace(0, float("nan")) - 1
) * 100

print("\nWEEKLY EXPERIMENT ANALYSIS")
print(weekly.round(4).to_string())

weekly.to_csv(dataset / "weekly_experiment_analysis.csv")

plt.figure(figsize=(10, 5))

plt.plot(
    weekly.index,
    weekly["lift_percentage"],
    marker="o",
    label="Free Delivery Lift"
)

plt.axhline(0, linestyle="--")
plt.title("Weekly Free Delivery Experiment Lift")
plt.xlabel("Week Since Launch")
plt.ylabel("Lift Percentage (%)")
plt.xticks(weekly.index)
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()

plt.savefig(
    path / "SCREENSHOTS" / "weekly_experiment_lift.png",
    dpi=300
)

print("\nWEEKLY ANALYSIS COMPLETED")

plt.show()