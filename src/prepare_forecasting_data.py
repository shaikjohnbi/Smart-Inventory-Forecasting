
import os
import pandas as pd

print("Loading forecasting dataset...")

df = pd.read_csv(
    "data/processed/retail_sales_integrated.csv.gz",
    compression="gzip",
    low_memory=False
)

df["date"] = pd.to_datetime(df["date"])

df = df.sort_values(
    ["store_nbr", "family", "date"]
).reset_index(drop=True)

# TIME FEATURES
df["day"] = df["date"].dt.day
df["day_of_week"] = df["date"].dt.day_of_week
df["week_of_year"] = df["date"].dt.isocalendar().week.astype("int16")
df["month"] = df["date"].dt.month
df["quarter"] = df["date"].dt.quarter
df["year"] = df["date"].dt.year
df["is_weekend"] = (df["day_of_week"] >= 5).astype("int8")

# LAG FEATURES
grouped = df.groupby(
    ["store_nbr", "family"],
    sort=False
)["sales"]

df["lag_1"] = grouped.shift(1)
df["lag_7"] = grouped.shift(7)
df["lag_14"] = grouped.shift(14)
df["lag_30"] = grouped.shift(30)

# ROLLING FEATURES
df["rolling_mean_7"] = grouped.transform(
    lambda s: s.shift(1).rolling(7, min_periods=7).mean()
)

df["rolling_mean_30"] = grouped.transform(
    lambda s: s.shift(1).rolling(30, min_periods=30).mean()
)

# SELECT FEATURES
columns = [
    "date", "store_nbr", "family", "city", "state",
    "store_type", "cluster", "sales", "onpromotion",
    "month", "day", "day_of_week", "week_of_year",
    "quarter", "year", "is_weekend",
    "is_holiday", "is_national_holiday",
    "is_local_holiday", "is_regional_holiday",
    "lag_1", "lag_7", "lag_14", "lag_30",
    "rolling_mean_7", "rolling_mean_30"
]

forecast_df = df[columns].copy()

# REMOVE ROWS WITHOUT REQUIRED HISTORY
forecast_df = forecast_df.dropna(
    subset=[
        "lag_1", "lag_7", "lag_14", "lag_30",
        "rolling_mean_7", "rolling_mean_30"
    ]
).reset_index(drop=True)

# SAVE DATASET
os.makedirs("data/processed", exist_ok=True)

output_path = "data/processed/retail_forecasting_features.csv.gz"

forecast_df.to_csv(
    output_path,
    index=False,
    compression="gzip"
)

# FINAL REPORT
print("\n--- FORECASTING PREPARATION COMPLETED ---")
print("Dataset shape:", forecast_df.shape)
print("Unique stores:", forecast_df["store_nbr"].nunique())
print("Product families:", forecast_df["family"].nunique())
print("Start date:", forecast_df["date"].min())
print("End date:", forecast_df["date"].max())

print("\n--- MISSING VALUES ---")
print(
    forecast_df[
        ["lag_1", "lag_7", "lag_30",
         "rolling_mean_7", "rolling_mean_30"]
    ].isnull().sum()
)

print("\n--- FIRST 5 RECORDS ---")
print(forecast_df.head())

print("\nSaved successfully:", output_path)
