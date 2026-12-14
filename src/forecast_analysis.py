
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("=" * 65)
print("SMART RETAIL DEMAND FORECASTING - FORECAST ANALYSIS")
print("=" * 65)

# --------------------------------------------------
# 1. LOAD PREDICTIONS
# --------------------------------------------------

print("\n1. Loading prediction results...")

df = pd.read_csv(
    "reports/forecast_predictions.csv",
    parse_dates=["date"]
)

print("Dataset shape:", df.shape)
print(df.head())

# --------------------------------------------------
# 2. CREATE ERROR COLUMNS
# --------------------------------------------------

print("\n2. Calculating prediction errors...")

df["error"] = df["sales"] - df["predicted_sales"]

df["absolute_error"] = df["error"].abs()

df["percentage_error"] = np.where(
    df["sales"] != 0,
    (df["absolute_error"] / df["sales"]) * 100,
    np.nan
)

print("\n--- ERROR ANALYSIS ---")
print("Mean Absolute Error:", round(df["absolute_error"].mean(), 4))
print("Mean Error:", round(df["error"].mean(), 4))
print("Maximum Absolute Error:", round(df["absolute_error"].max(), 4))

# --------------------------------------------------
# 3. CREATE OUTPUT FOLDER
# --------------------------------------------------

os.makedirs("reports/figures", exist_ok=True)

# --------------------------------------------------
# 4. DAILY ACTUAL VS PREDICTED SALES
# --------------------------------------------------

print("\n3. Creating daily sales comparison...")

daily_sales = (
    df.groupby("date")
    .agg(
        actual_sales=("sales", "sum"),
        predicted_sales=("predicted_sales", "sum")
    )
    .reset_index()
)

plt.figure(figsize=(15, 6))

plt.plot(
    daily_sales["date"],
    daily_sales["actual_sales"],
    label="Actual Sales"
)

plt.plot(
    daily_sales["date"],
    daily_sales["predicted_sales"],
    label="Predicted Sales"
)

plt.title("Daily Actual vs Predicted Sales")
plt.xlabel("Date")
plt.ylabel("Total Sales")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "reports/figures/actual_vs_predicted_sales.png",
    dpi=300
)

plt.close()

# --------------------------------------------------
# 5. ACTUAL VS PREDICTED SCATTER PLOT
# --------------------------------------------------

print("4. Creating actual vs predicted scatter plot...")

sample_df = df.sample(
    n=min(10000, len(df)),
    random_state=42
)

plt.figure(figsize=(8, 8))

plt.scatter(
    sample_df["sales"],
    sample_df["predicted_sales"],
    alpha=0.3
)

max_value = max(
    sample_df["sales"].max(),
    sample_df["predicted_sales"].max()
)

plt.plot(
    [0, max_value],
    [0, max_value],
    linestyle="--",
    label="Perfect Prediction"
)

plt.title("Actual vs Predicted Sales")
plt.xlabel("Actual Sales")
plt.ylabel("Predicted Sales")
plt.legend()
plt.tight_layout()

plt.savefig(
    "reports/figures/actual_vs_predicted_scatter.png",
    dpi=300
)

plt.close()

# --------------------------------------------------
# 6. PREDICTION ERROR DISTRIBUTION
# --------------------------------------------------

print("5. Creating prediction error distribution...")

plt.figure(figsize=(10, 6))

plt.hist(
    df["error"],
    bins=60
)

plt.title("Prediction Error Distribution")
plt.xlabel("Actual Sales - Predicted Sales")
plt.ylabel("Frequency")
plt.tight_layout()

plt.savefig(
    "reports/figures/prediction_error_distribution.png",
    dpi=300
)

plt.close()

# --------------------------------------------------
# 7. TOP 10 PRODUCT FAMILIES
# --------------------------------------------------

print("6. Analyzing product family predictions...")

family_sales = (
    df.groupby("family")
    .agg(
        actual_sales=("sales", "sum"),
        predicted_sales=("predicted_sales", "sum")
    )
    .sort_values(
        "actual_sales",
        ascending=False
    )
    .head(10)
)

print("\n--- TOP 10 PRODUCT FAMILIES ---")
print(family_sales.round(2))

family_sales.plot(
    kind="bar",
    figsize=(14, 6)
)

plt.title("Top 10 Product Families: Actual vs Predicted")
plt.xlabel("Product Family")
plt.ylabel("Total Sales")
plt.xticks(rotation=45, ha="right")
plt.legend(["Actual Sales", "Predicted Sales"])
plt.tight_layout()

plt.savefig(
    "reports/figures/top_10_family_predictions.png",
    dpi=300
)

plt.close()

# --------------------------------------------------
# 8. STORE-WISE ACTUAL VS PREDICTED SALES
# --------------------------------------------------

print("\n7. Analyzing store predictions...")

store_sales = (
    df.groupby("store_nbr")
    .agg(
        actual_sales=("sales", "sum"),
        predicted_sales=("predicted_sales", "sum")
    )
    .sort_values(
        "actual_sales",
        ascending=False
    )
)

print("\n--- TOP 10 STORES ---")
print(store_sales.head(10).round(2))

store_sales.head(10).plot(
    kind="bar",
    figsize=(13, 6)
)

plt.title("Top 10 Stores: Actual vs Predicted Sales")
plt.xlabel("Store Number")
plt.ylabel("Total Sales")
plt.legend(["Actual Sales", "Predicted Sales"])
plt.tight_layout()

plt.savefig(
    "reports/figures/top_10_store_predictions.png",
    dpi=300
)

plt.close()

# --------------------------------------------------
# 9. MODEL PERFORMANCE COMPARISON
# --------------------------------------------------

print("\n8. Loading model metrics...")

metrics = pd.read_csv(
    "reports/model_metrics.csv"
)

print("\n--- MODEL METRICS ---")
print(metrics.round(4).to_string(index=False))

plt.figure(figsize=(9, 6))

plt.bar(
    metrics["Model"],
    metrics["MAE"]
)

plt.title("Model Comparison - MAE")
plt.xlabel("Model")
plt.ylabel("Mean Absolute Error")
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig(
    "reports/figures/model_comparison_mae.png",
    dpi=300
)

plt.close()

# --------------------------------------------------
# 10. SAVE SUMMARY REPORT
# --------------------------------------------------

print("\n9. Saving forecast analysis summary...")

summary = pd.DataFrame({
    "Metric": [
        "Total Test Records",
        "Actual Total Sales",
        "Predicted Total Sales",
        "Mean Absolute Error",
        "Mean Prediction Error",
        "Maximum Absolute Error"
    ],
    "Value": [
        len(df),
        df["sales"].sum(),
        df["predicted_sales"].sum(),
        df["absolute_error"].mean(),
        df["error"].mean(),
        df["absolute_error"].max()
    ]
})

summary.to_csv(
    "reports/forecast_analysis_summary.csv",
    index=False
)

print("\n--- FORECAST ANALYSIS SUMMARY ---")
print(summary.to_string(index=False))

# --------------------------------------------------
# 11. COMPLETION
# --------------------------------------------------

print("\n--- GENERATED CHARTS ---")

for file in os.listdir("reports/figures"):
    if file.endswith(".png"):
        print(file)

print("\n" + "=" * 65)
print("FORECAST ANALYSIS COMPLETED SUCCESSFULLY!")
print("=" * 65)
