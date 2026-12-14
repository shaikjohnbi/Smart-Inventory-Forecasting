
import pandas as pd

# Load integrated dataset
df = pd.read_csv(
    "data/processed/retail_sales_integrated.csv.gz",
    compression="gzip",
    low_memory=False
)

# Product family sales analysis
family_sales = (
    df.groupby("family")["sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n--- PRODUCT FAMILY SALES ANALYSIS ---")
print(family_sales)

print("\n--- TOP 10 PRODUCT FAMILIES ---")
print(family_sales.head(10))

print("\n--- LOWEST 5 PRODUCT FAMILIES ---")
print(family_sales.tail(5))


import matplotlib.pyplot as plt
import os

# Create folder for charts
os.makedirs("reports/figures", exist_ok=True)

# Select top 10 product families
top_10 = family_sales.head(10).sort_values()

# Create horizontal bar chart
plt.figure(figsize=(12, 7))

top_10.plot(kind="barh")

plt.title("Top 10 Product Families by Total Sales")
plt.xlabel("Total Sales")
plt.ylabel("Product Family")

plt.tight_layout()

# Save chart
plt.savefig(
    "reports/figures/top_10_product_families.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nTop 10 product sales chart saved successfully!")

# STORE PERFORMANCE ANALYSIS

store_sales = (
    df.groupby("store_nbr")["sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n--- TOP 10 STORES BY SALES ---")
print(store_sales.head(10))

print("\n--- LOWEST 5 STORES BY SALES ---")
print(store_sales.tail(5))

print("\nTotal number of stores:", df["store_nbr"].nunique())

# TOP 10 STORE PERFORMANCE CHART

top_10_stores = store_sales.head(10).sort_values()

plt.figure(figsize=(12, 7))

top_10_stores.plot(kind="barh")

plt.title("Top 10 Stores by Total Sales")
plt.xlabel("Total Sales")
plt.ylabel("Store Number")

plt.tight_layout()

plt.savefig(
    "reports/figures/top_10_stores.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nTop 10 store chart saved successfully!")

# MONTHLY SALES TREND ANALYSIS

monthly_sales = (
    df.groupby("month")["sales"]
    .sum()
    .sort_index()
)

print("\n--- MONTHLY SALES ANALYSIS ---")
print(monthly_sales)

print("\nHighest sales month:",
      monthly_sales.idxmax())

print("Highest monthly sales:",
      monthly_sales.max())

print("\nLowest sales month:",
      monthly_sales.idxmin())

print("Lowest monthly sales:",
      monthly_sales.min())

# MONTHLY SALES CHART

plt.figure(figsize=(12, 6))

monthly_sales.plot(kind="bar")

plt.title("Monthly Sales Distribution")
plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "reports/figures/monthly_sales_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nMonthly sales chart saved successfully!")

# YEARLY SALES ANALYSIS

yearly_sales = (
    df.groupby("year")["sales"]
    .sum()
    .sort_index()
)

print("\n--- YEARLY SALES ANALYSIS ---")
print(yearly_sales)

print("\nHighest sales year:", yearly_sales.idxmax())
print("Highest yearly sales:", yearly_sales.max())

print("\nLowest sales year:", yearly_sales.idxmin())
print("Lowest yearly sales:", yearly_sales.min())

# YEARLY SALES CHART

plt.figure(figsize=(10, 6))

yearly_sales.plot(kind="bar")

plt.title("Yearly Sales Trend")
plt.xlabel("Year")
plt.ylabel("Total Sales")

plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "reports/figures/yearly_sales_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nYearly sales chart saved successfully!")

# STORE TYPE SALES ANALYSIS

store_type_sales = (
    df.groupby("store_type")["sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n--- STORE TYPE SALES ANALYSIS ---")
print(store_type_sales)

print("\nHighest performing store type:",
      store_type_sales.idxmax())

print("Highest store type sales:",
      store_type_sales.max())

print("\nNumber of stores by type:")
print(
    df.groupby("store_type")["store_nbr"].nunique()
)

# STORE TYPE SALES CHART

plt.figure(figsize=(9, 6))

store_type_sales.plot(kind="bar")

plt.title("Sales Performance by Store Type")
plt.xlabel("Store Type")
plt.ylabel("Total Sales")

plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "reports/figures/store_type_sales.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nStore type sales chart saved successfully!")

# CITY-WISE SALES ANALYSIS

city_sales = (
    df.groupby("city")["sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n--- TOP 10 CITIES BY SALES ---")
print(city_sales.head(10))

print("\n--- LOWEST 5 CITIES BY SALES ---")
print(city_sales.tail(5))

print("\nTotal number of cities:",
      df["city"].nunique())

# CITY-WISE SALES CHART

top_10_cities = city_sales.head(10).sort_values()

plt.figure(figsize=(12, 7))

top_10_cities.plot(kind="barh")

plt.title("Top 10 Cities by Total Sales")
plt.xlabel("Total Sales")
plt.ylabel("City")

plt.tight_layout()

plt.savefig(
    "reports/figures/top_10_cities.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nCity-wise sales chart saved successfully!")

# PRODUCT DEMAND ANALYSIS

product_demand = (
    df.groupby("family")["sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n--- TOP 10 PRODUCTS BY DEMAND ---")
print(product_demand.head(10))

print("\n--- LOWEST 5 PRODUCTS BY DEMAND ---")
print(product_demand.tail(5))


# PRODUCT DEMAND CHART

top_10_products = product_demand.head(10).sort_values()

plt.figure(figsize=(12, 7))

top_10_products.plot(kind="barh")

plt.title("Top 10 Product Families by Sales Volume")
plt.xlabel("Total Sales")
plt.ylabel("Product Family")

plt.tight_layout()

plt.savefig(
    "reports/figures/top_10_product_demand.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nProduct demand chart saved successfully!")



# PROMOTION IMPACT COMPARISON

df["promotion_status"] = (
    df["onpromotion"] > 0
).map({
    True: "Promotion",
    False: "No Promotion"
})

promotion_comparison = (
    df.groupby("promotion_status")["sales"]
    .agg(["sum", "mean", "count"])
)

print("\n--- PROMOTION IMPACT COMPARISON ---")
print(promotion_comparison.to_string())

# PROMOTION IMPACT CHART

plt.figure(figsize=(9, 6))

promotion_comparison["mean"].plot(
    kind="bar"
)

plt.title("Average Sales: Promotion vs No Promotion")
plt.xlabel("Promotion Status")
plt.ylabel("Average Sales")

plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "reports/figures/promotion_impact.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nPromotion impact chart saved successfully!")

# HOLIDAY IMPACT ANALYSIS

holiday_comparison = (
    df.groupby("is_holiday")["sales"]
    .agg(["sum", "mean", "count"])
)

print("\n--- HOLIDAY IMPACT ANALYSIS ---")
print(holiday_comparison.to_string())

print("\nAverage sales on normal days:",
      holiday_comparison.loc[0, "mean"])

print("Average sales on holidays:",
      holiday_comparison.loc[1, "mean"])
# HOLIDAY IMPACT CHART

holiday_comparison["mean"].rename(
    index={
        0: "Normal Day",
        1: "Holiday"
    }
).plot(kind="bar", figsize=(9, 6))

plt.title("Average Sales: Normal Days vs Holidays")
plt.xlabel("Day Type")
plt.ylabel("Average Sales")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "reports/figures/holiday_impact.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nHoliday impact chart saved successfully!")

# DAY OF WEEK SALES ANALYSIS

df["date"] = pd.to_datetime(df["date"])

df["day_of_week"] = df["date"].dt.day_name()

weekday_sales = (
    df.groupby("day_of_week")["sales"]
    .agg(["sum", "mean", "count"])
)

weekday_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

weekday_sales = weekday_sales.reindex(weekday_order)

print("\n--- DAY OF WEEK SALES ANALYSIS ---")
print(weekday_sales.to_string())
# WEEKDAY SALES CHART

plt.figure(figsize=(10, 6))

weekday_sales["mean"].plot(kind="bar")

plt.title("Average Sales by Day of Week")
plt.xlabel("Day of Week")
plt.ylabel("Average Sales")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "reports/figures/weekday_sales.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nWeekday sales chart saved successfully!")
# OIL PRICE VS SALES ANALYSIS

oil_sales = df.groupby("date").agg(
    average_oil_price=("dcoilwtico", "mean"),
    total_sales=("sales", "sum")
)

correlation = oil_sales["average_oil_price"].corr(
    oil_sales["total_sales"]
)

print("\n--- OIL PRICE VS SALES ANALYSIS ---")
print("Correlation between oil price and sales:", correlation)

print("\nOil price summary:")
print(oil_sales["average_oil_price"].describe())

print("\nDaily sales summary:")
print(oil_sales["total_sales"].describe())
# OIL PRICE VS SALES CHART

plt.figure(figsize=(10, 6))

plt.scatter(
    oil_sales["average_oil_price"],
    oil_sales["total_sales"],
    alpha=0.5
)

plt.title("Oil Price vs Daily Retail Sales")
plt.xlabel("Average Oil Price")
plt.ylabel("Daily Total Sales")

plt.tight_layout()

plt.savefig(
    "reports/figures/oil_price_vs_sales.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nOil price vs sales chart saved successfully!")
# TRANSACTIONS VS SALES ANALYSIS

transaction_sales = df.groupby(
    ["date", "store_nbr"]
).agg(
    total_transactions=("transactions", "first"),
    total_sales=("sales", "sum")
).dropna()

correlation = transaction_sales[
    "total_transactions"
].corr(
    transaction_sales["total_sales"]
)

print("\n--- TRANSACTIONS VS SALES ANALYSIS ---")

print(
    "Correlation between transactions and sales:",
    correlation
)

print("\nTransactions summary:")
print(transaction_sales["total_transactions"].describe())

print("\nSales summary:")
print(transaction_sales["total_sales"].describe())

# TRANSACTIONS VS SALES CHART

plt.figure(figsize=(10, 6))

plt.scatter(
    transaction_sales["total_transactions"],
    transaction_sales["total_sales"],
    alpha=0.4
)

plt.title("Transactions vs Retail Sales")
plt.xlabel("Number of Transactions")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig(
    "reports/figures/transactions_vs_sales.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nTransactions vs sales chart saved successfully!")
# STORE CLUSTER PERFORMANCE ANALYSIS

cluster_sales = (
    df.groupby("cluster")["sales"]
    .agg(["sum", "mean", "count"])
    .sort_values("sum", ascending=False)
)

print("\n--- STORE CLUSTER PERFORMANCE ---")
print(cluster_sales.to_string())

print("\nTop performing cluster:")
print(cluster_sales.head(1))

print("\nLowest performing cluster:")
print(cluster_sales.tail(1))
# STORE CLUSTER PERFORMANCE CHART

plt.figure(figsize=(12, 6))

cluster_sales["sum"].sort_index().plot(kind="bar")

plt.title("Total Sales by Store Cluster")
plt.xlabel("Store Cluster")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    "reports/figures/cluster_performance.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nCluster performance chart saved successfully!")
# STORE CLUSTER PERFORMANCE CHART

plt.figure(figsize=(12, 6))

cluster_sales["sum"].sort_index().plot(kind="bar")

plt.title("Total Sales by Store Cluster")
plt.xlabel("Store Cluster")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    "reports/figures/cluster_performance.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nCluster performance chart saved successfully!")