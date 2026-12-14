import pandas as pd

# Load supporting datasets

stores = pd.read_csv("data/raw/stores.csv")
oil = pd.read_csv("data/raw/oil.csv")
oil["dcoilwtico_original"] = oil["dcoilwtico"]

oil["dcoilwtico"] = oil["dcoilwtico"].bfill()

print("\n--- OIL DATA CLEANING ---")
print("Missing before:", oil["dcoilwtico_original"].isnull().sum())
print("Missing after:", oil["dcoilwtico"].isnull().sum())
holidays = pd.read_csv("data/raw/holidays_events.csv")
transactions = pd.read_csv("data/raw/transactions.csv")

print("\n--- STORES DATA ---")
print(stores.head())
print("Shape:", stores.shape)

print("\n--- OIL DATA ---")
print(oil.head())
print("Shape:", oil.shape)

print("\n--- HOLIDAYS DATA ---")
print(holidays.head())
print("Shape:", holidays.shape)

print("\n--- TRANSACTIONS DATA ---")
print(transactions.head())
print("Shape:", transactions.shape)
print("\n--- MISSING VALUES CHECK ---")

print("\nStores:")
print(stores.isnull().sum())

print("\nOil:")
print(oil.isnull().sum())

print("\nHolidays:")
print(holidays.isnull().sum())

print("\nTransactions:")
print(transactions.isnull().sum())
print("\n--- DUPLICATE RECORDS CHECK ---")

print("Stores:", stores.duplicated().sum())
print("Oil:", oil.duplicated().sum())
print("Holidays:", holidays.duplicated().sum())
print("Transactions:", transactions.duplicated().sum())
# Convert date columns into datetime format
oil["date"] = pd.to_datetime(oil["date"])
holidays["date"] = pd.to_datetime(holidays["date"])
transactions["date"] = pd.to_datetime(transactions["date"])

print("\n--- DATE CONVERSION CHECK ---")
print("Oil:", oil["date"].dtype)
print("Holidays:", holidays["date"].dtype)
print("Transactions:", transactions["date"].dtype)
