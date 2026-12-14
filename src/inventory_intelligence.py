
import os
import numpy as np
import pandas as pd

print("=" * 65)
print("SMART RETAIL - INVENTORY INTELLIGENCE")
print("=" * 65)

# --------------------------------------------------
# 1. LOAD FORECAST PREDICTIONS
# --------------------------------------------------

print("\n1. Loading forecast predictions...")

df = pd.read_csv(
    "reports/forecast_predictions.csv",
    parse_dates=["date"]
)

print("Prediction dataset:", df.shape)

# --------------------------------------------------
# 2. DEFINE INVENTORY PLANNING ASSUMPTIONS
# --------------------------------------------------

# These are example planning assumptions.
LEAD_TIME_DAYS = 7
REVIEW_PERIOD_DAYS = 7
SERVICE_LEVEL_Z = 1.645  # Approximately 95% service level

print("\n2. Inventory planning assumptions")
print("Lead time:", LEAD_TIME_DAYS, "days")
print("Review period:", REVIEW_PERIOD_DAYS, "days")
print("Service level: Approximately 95%")

# --------------------------------------------------
# 3. CALCULATE DAILY PREDICTED DEMAND
# --------------------------------------------------

print("\n3. Calculating daily predicted demand...")

daily_demand = (
    df.groupby(
        ["store_nbr", "family", "date"]
    )["predicted_sales"]
    .sum()
    .reset_index()
)

daily_demand = daily_demand.sort_values(
    ["store_nbr", "family", "date"]
)

print("Daily demand records:", len(daily_demand))

# --------------------------------------------------
# 4. CALCULATE DEMAND STATISTICS
# --------------------------------------------------

print("\n4. Calculating demand statistics...")

inventory = (
    daily_demand.groupby(
        ["store_nbr", "family"]
    )["predicted_sales"]
    .agg(
        average_daily_demand="mean",
        demand_std="std",
        total_predicted_demand="sum",
        observed_days="count"
    )
    .reset_index()
)

inventory["demand_std"] = (
    inventory["demand_std"].fillna(0)
)

# --------------------------------------------------
# 5. CALCULATE SAFETY STOCK
# --------------------------------------------------

print("\n5. Calculating safety stock...")

inventory["safety_stock"] = (
    SERVICE_LEVEL_Z
    * inventory["demand_std"]
    * np.sqrt(LEAD_TIME_DAYS)
)

# --------------------------------------------------
# 6. CALCULATE REORDER POINT
# --------------------------------------------------

print("\n6. Calculating reorder points...")

inventory["lead_time_demand"] = (
    inventory["average_daily_demand"]
    * LEAD_TIME_DAYS
)

inventory["reorder_point"] = (
    inventory["lead_time_demand"]
    + inventory["safety_stock"]
)

# --------------------------------------------------
# 7. CALCULATE REVIEW PERIOD DEMAND
# --------------------------------------------------

print("\n7. Calculating review period demand...")

inventory["review_period_demand"] = (
    inventory["average_daily_demand"]
    * REVIEW_PERIOD_DAYS
)

# --------------------------------------------------
# 8. CREATE INVENTORY PRIORITY
# --------------------------------------------------

print("\n8. Identifying inventory priorities...")

# Higher safety stock relative to average demand
# indicates greater demand variability.

inventory["demand_variability"] = np.where(
    inventory["average_daily_demand"] > 0,
    inventory["demand_std"]
    / inventory["average_daily_demand"],
    0
)

inventory["inventory_priority"] = np.select(
    [
        inventory["demand_variability"] >= 1,
        inventory["demand_variability"] >= 0.5
    ],
    [
        "High",
        "Medium"
    ],
    default="Normal"
)

# --------------------------------------------------
# 9. ROUND PLANNING VALUES
# --------------------------------------------------

numeric_columns = [
    "average_daily_demand",
    "demand_std",
    "total_predicted_demand",
    "safety_stock",
    "lead_time_demand",
    "reorder_point",
    "review_period_demand",
    "demand_variability"
]

inventory[numeric_columns] = (
    inventory[numeric_columns].round(2)
)

# --------------------------------------------------
# 10. SORT INVENTORY RECOMMENDATIONS
# --------------------------------------------------

inventory = inventory.sort_values(
    ["inventory_priority", "reorder_point"],
    ascending=[True, False]
)

# --------------------------------------------------
# 11. SAVE INVENTORY REPORT
# --------------------------------------------------

print("\n9. Saving inventory recommendations...")

os.makedirs("reports", exist_ok=True)

output_path = "reports/inventory_recommendations.csv"

inventory.to_csv(
    output_path,
    index=False
)

# --------------------------------------------------
# 12. DISPLAY TOP RECOMMENDATIONS
# --------------------------------------------------

print("\n--- TOP 20 INVENTORY RECOMMENDATIONS ---")

print(
    inventory[
        [
            "store_nbr",
            "family",
            "average_daily_demand",
            "safety_stock",
            "reorder_point",
            "review_period_demand",
            "inventory_priority"
        ]
    ].head(20).to_string(index=False)
)

# --------------------------------------------------
# 13. PRIORITY SUMMARY
# --------------------------------------------------

print("\n--- INVENTORY PRIORITY SUMMARY ---")

priority_summary = (
    inventory["inventory_priority"]
    .value_counts()
    .rename_axis("Priority")
    .reset_index(name="Store-Product Combinations")
)

print(priority_summary.to_string(index=False))

# --------------------------------------------------
# 14. FINAL SUMMARY
# --------------------------------------------------

print("\n--- INVENTORY ANALYSIS SUMMARY ---")
print("Total store-product combinations:", len(inventory))
print("Average reorder point:", round(inventory["reorder_point"].mean(), 2))
print("Total predicted demand:", round(inventory["total_predicted_demand"].sum(), 2))

print("\nSaved:", output_path)

print("\n" + "=" * 65)
print("INVENTORY INTELLIGENCE COMPLETED!")
print("=" * 65)
