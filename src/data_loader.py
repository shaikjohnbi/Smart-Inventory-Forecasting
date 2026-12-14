import pandas as pd

# Load retail sales dataset
data_path = "data/raw/train.csv"

df = pd.read_csv(data_path)

# Display first 5 records
print(df.head())
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
print(df.info())
print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())
# Convert date column to datetime
df["date"] = pd.to_datetime(df["date"])

print("\nDate Conversion:")
print(df["date"].dtype)

print("\nDate Range:")
print("Start Date:", df["date"].min())
print("End Date:", df["date"].max())
print("\n--- SALES SUMMARY ---")

print("Total Sales:", df["sales"].sum())

print("Average Sales:", df["sales"].mean())

print("Maximum Sales:", df["sales"].max())

print("Minimum Sales:", df["sales"].min())
print("\n--- TOP 10 PRODUCT FAMILIES ---")

family_sales = (
    df.groupby("family")["sales"]
    .sum()
    .sort_values(ascending=False)
)

print(family_sales.head(10))
print("\n--- TOP 10 STORES ---")

store_sales = (
    df.groupby("store_nbr")["sales"]
    .sum()
    .sort_values(ascending=False)
)

print(store_sales.head(10))
print("\n--- MONTHLY SALES ---")

df["month"] = df["date"].dt.month

monthly_sales = (
    df.groupby("month")["sales"]
    .sum()
    .sort_values(ascending=False)
)

print(monthly_sales)
import matplotlib.pyplot as plt

monthly_sales = df.groupby("month")["sales"].sum()

plt.figure(figsize=(12, 6))

monthly_sales.plot(kind="bar")

plt.title("Monthly Retail Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig("monthly_sales.png")

plt.show()
print("\n--- YEARLY SALES ---")

df["year"] = df["date"].dt.year

yearly_sales = (
    df.groupby("year")["sales"]
    .sum()
)

print(yearly_sales)
print("\n--- DAILY SALES TREND ---")

daily_sales = (
    df.groupby("date")["sales"]
    .sum()
)

print(daily_sales.head(10))
print("\nAverage Daily Sales:", daily_sales.mean())
print("Highest Daily Sales:", daily_sales.max())
# Daily Sales Visualization

plt.figure(figsize=(15, 6))

daily_sales.plot(kind="line")

plt.title("Daily Retail Sales Trend")
plt.xlabel("Date")
plt.ylabel("Total Sales")

plt.grid(True)
plt.tight_layout()

plt.savefig("daily_sales_trend.png")

plt.show()
# Load store information
stores = pd.read_csv("data/raw/stores.csv")

# Merge sales data with store information
sales_with_stores = pd.merge(
    df,
    stores,
    on="store_nbr",
    how="left"
)

print("\n--- SALES + STORES MERGE ---")
print("Original sales shape:", df.shape)
print("After merge shape:", sales_with_stores.shape)
print("\nMerged columns:")
print(sales_with_stores.columns.tolist())
print("\nMissing values after merge:")
print(sales_with_stores.isnull().sum())
# ==================================
# MERGE OIL DATA
# ==================================

oil = pd.read_csv("data/raw/oil.csv")

oil["date"] = pd.to_datetime(oil["date"])
oil["dcoilwtico"] = oil["dcoilwtico"].ffill()
oil["dcoilwtico"] = oil["dcoilwtico"].bfill()

sales_with_stores["date"] = pd.to_datetime(sales_with_stores["date"])

sales_with_oil = pd.merge(
    sales_with_stores,
    oil[["date", "dcoilwtico"]],
    on="date",
    how="left"
)

print("\n--- SALES + STORES + OIL MERGE ---")
print("Before oil merge:", sales_with_stores.shape)
print("After oil merge:", sales_with_oil.shape)
print("Missing oil prices:", sales_with_oil["dcoilwtico"].isnull().sum())


# ==================================
# HANDLE MISSING OIL PRICES
# ==================================

sales_with_oil = sales_with_oil.sort_values("date")

sales_with_oil["dcoilwtico"] = (
    sales_with_oil["dcoilwtico"]
    .ffill()
    .bfill()
)

print("\n--- OIL MISSING VALUES AFTER CLEANING ---")
print("Missing oil prices:", sales_with_oil["dcoilwtico"].isnull().sum())
# ==================================
# MERGE TRANSACTIONS DATA
# ==================================

transactions = pd.read_csv("data/raw/transactions.csv")

transactions["date"] = pd.to_datetime(transactions["date"])

sales_with_oil = pd.merge(
    sales_with_oil,
    transactions,
    on=["date", "store_nbr"],
    how="left"
)

print("\n--- TRANSACTIONS MERGE ---")
print("Merged dataset shape:", sales_with_oil.shape)

print("\nMissing transaction values:")
print(sales_with_oil["transactions"].isnull().sum())
# ==================================
# TRANSACTION MISSING VALUE ANALYSIS
# ==================================

missing_transactions = sales_with_oil[
    sales_with_oil["transactions"].isnull()
]

print("\n--- TRANSACTION MISSING ANALYSIS ---")
print("Missing records:", len(missing_transactions))

print("\nMissing records by year:")
print(
    missing_transactions.groupby("year").size()
)

print("\nMissing records by store:")
print(
    missing_transactions.groupby("store_nbr").size().head(10)
)
# ==================================
# INVESTIGATE MISSING TRANSACTIONS
# ==================================

missing_dates = missing_transactions.groupby(
    ["date", "store_nbr"]
).size()

print("\n--- MISSING STORE-DATE COMBINATIONS ---")
print("Missing combinations:", len(missing_dates))

print("\nSample missing combinations:")
print(missing_dates.head(10))

# ==================================
# MISSING TRANSACTION DATE ANALYSIS
# ==================================

missing_date_count = missing_transactions["date"].nunique()

print("\n--- MISSING TRANSACTION DATE SUMMARY ---")
print("Unique missing dates:", missing_date_count)

print(
    "First missing date:",
    missing_transactions["date"].min()
)

print(
    "Last missing date:",
    missing_transactions["date"].max()
)
# ==================================
# TRANSACTION DATA QUALITY FLAG
# ==================================

sales_with_oil["transactions_missing"] = (
    sales_with_oil["transactions"].isnull().astype(int)
)

print("\n--- TRANSACTION DATA QUALITY ---")
print(
    sales_with_oil["transactions_missing"].value_counts()
)

print(
    "\nMissing transaction percentage:",
    round(
        sales_with_oil["transactions_missing"].mean() * 100,
        2
    ),
    "%"
)
# ==================================
# MERGE HOLIDAY DATA
# ==================================

holidays = pd.read_csv("data/raw/holidays_events.csv")

holidays["date"] = pd.to_datetime(holidays["date"])

# Keep national holidays and events for now
national_holidays = holidays[
    holidays["locale"] == "National"
].copy()

# Remove duplicate dates to avoid multiplying sales rows
national_holidays = national_holidays.drop_duplicates(
    subset=["date"]
)

sales_final = pd.merge(
    sales_with_oil,
    national_holidays[["date", "type", "description"]],
    on="date",
    how="left"
)

print("\n--- HOLIDAY MERGE ---")
print("Before merge:", sales_with_oil.shape)
print("After merge:", sales_final.shape)

print("\nMissing holiday descriptions:")
print(sales_final["description"].isnull().sum())
# ==================================
# CREATE NATIONAL HOLIDAY FEATURE
# ==================================

sales_final["is_national_holiday"] = (
    sales_final["description"].notna().astype(int)
)

print("\n--- NATIONAL HOLIDAY ANALYSIS ---")

print(
    sales_final["is_national_holiday"].value_counts()
)

print(
    "\nNational holiday percentage:",
    round(
        sales_final["is_national_holiday"].mean() * 100,
        2
    ),
    "%"
)
# ==================================
# REGIONAL AND LOCAL HOLIDAY ANALYSIS
# ==================================

print("\n--- HOLIDAY TYPES ---")
print(holidays["locale"].value_counts())

print("\n--- HOLIDAY LOCALE NAMES ---")
print(holidays.groupby("locale")["locale_name"].nunique())

print("\n--- STORE LOCATIONS ---")
print(stores[["city", "state"]].drop_duplicates().head(10))
# ==================================
# CHECK HOLIDAY LOCATION NAMES
# ==================================

print("\n--- LOCAL HOLIDAY LOCATIONS ---")
print(
    holidays.loc[
        holidays["locale"] == "Local",
        "locale_name"
    ].unique()
)

print("\n--- REGIONAL HOLIDAY LOCATIONS ---")
print(
    holidays.loc[
        holidays["locale"] == "Regional",
        "locale_name"
    ].unique()
)

print("\n--- STORE STATES ---")
print(stores["state"].unique())
# ==================================
# MERGE LOCAL HOLIDAYS
# ==================================

local_holidays = holidays[
    holidays["locale"] == "Local"
][["date", "locale_name"]].copy()

# Match holiday location name with store city
local_holidays = local_holidays.rename(
    columns={"locale_name": "city"}
)

# Remove duplicate date-city combinations
local_holidays = local_holidays.drop_duplicates(
    subset=["date", "city"]
)

# Create holiday indicator
local_holidays["is_local_holiday"] = 1

# Merge with sales dataset
sales_final = pd.merge(
    sales_final,
    local_holidays,
    on=["date", "city"],
    how="left"
)

# Regular dates receive 0
sales_final["is_local_holiday"] = (
    sales_final["is_local_holiday"].fillna(0).astype(int)
)

print("\n--- LOCAL HOLIDAY MERGE ---")
print("Dataset shape:", sales_final.shape)

print("\nLocal holiday distribution:")
print(sales_final["is_local_holiday"].value_counts())
# ==================================
# MERGE REGIONAL HOLIDAYS
# ==================================

regional_holidays = holidays[
    holidays["locale"] == "Regional"
][["date", "locale_name"]].copy()

# Match regional holiday name with store state
regional_holidays = regional_holidays.rename(
    columns={"locale_name": "state"}
)

# Remove duplicate date-state combinations
regional_holidays = regional_holidays.drop_duplicates(
    subset=["date", "state"]
)

# Create holiday indicator
regional_holidays["is_regional_holiday"] = 1

# Merge with sales dataset
sales_final = pd.merge(
    sales_final,
    regional_holidays,
    on=["date", "state"],
    how="left"
)

# Regular dates receive 0
sales_final["is_regional_holiday"] = (
    sales_final["is_regional_holiday"].fillna(0).astype(int)
)

print("\n--- REGIONAL HOLIDAY MERGE ---")
print("Dataset shape:", sales_final.shape)

print("\nRegional holiday distribution:")
print(sales_final["is_regional_holiday"].value_counts())
# ==================================
# FINAL HOLIDAY DATA VALIDATION
# ==================================

print("\n--- FINAL HOLIDAY VALIDATION ---")

print("National holidays:")
print(sales_final["is_national_holiday"].value_counts())

print("\nLocal holidays:")
print(sales_final["is_local_holiday"].value_counts())

print("\nRegional holidays:")
print(sales_final["is_regional_holiday"].value_counts())

print("\nTotal dataset shape:", sales_final.shape)

print("\nMissing values in holiday indicators:")
print(
    sales_final[
        [
            "is_national_holiday",
            "is_local_holiday",
            "is_regional_holiday"
        ]
    ].isnull().sum()
)
# ==================================
# COMBINED HOLIDAY FEATURE
# ==================================

holiday_columns = [
    "is_national_holiday",
    "is_local_holiday",
    "is_regional_holiday"
]

sales_final["is_holiday"] = (
    sales_final[holiday_columns].max(axis=1)
)

print("\n--- COMBINED HOLIDAY ANALYSIS ---")
print(sales_final["is_holiday"].value_counts())

print(
    "\nTotal holiday records:",
    sales_final["is_holiday"].sum()
)

print("\nFinal dataset shape:", sales_final.shape)

print("\n--- FINAL DATASET COLUMNS ---")

print(sales_final.columns.tolist())

print("\n--- FINAL DATA TYPES ---")

print(sales_final.dtypes)

print("\n--- FINAL DATASET SAMPLE ---")

print(sales_final.head())

# Rename confusing merged columns

sales_final = sales_final.rename(columns={
    "type_x": "store_type",
    "type_y": "holiday_type"
})

print("\n--- CLEANED COLUMN NAMES ---")
print(sales_final.columns.tolist())

print("\n--- DUPLICATE COLUMN CHECK ---")
print(sales_final.columns.duplicated().sum())

print("\n--- STORE TYPE DISTRIBUTION ---")
print(sales_final["store_type"].value_counts())

print("\n--- HOLIDAY TYPE DISTRIBUTION ---")
print(sales_final["holiday_type"].value_counts(dropna=False))
import os

# Create processed data folder
os.makedirs("data/processed", exist_ok=True)

# Save integrated dataset
output_path = "data/processed/retail_sales_integrated.csv.gz"

sales_final.to_csv(
    output_path,
    index=False,
    compression="gzip"
)

print("\n--- DATASET SAVED SUCCESSFULLY ---")
print("File:", output_path)
print("Shape:", sales_final.shape)
print("File exists:", os.path.exists(output_path))
# Validate saved integrated dataset

print("\n--- SAVED DATASET VALIDATION ---")

saved_df = pd.read_csv(
    "data/processed/retail_sales_integrated.csv.gz",
    compression="gzip",
    low_memory=False,
    dtype={
        "holiday_type": "string",
        "description": "string"
    }
)


print("Shape:", saved_df.shape)

print("\nMissing values:")
print(saved_df.isnull().sum())

print("\nDuplicate rows:", saved_df.duplicated().sum())

print("\nFirst 5 rows:")
print(saved_df.head())
