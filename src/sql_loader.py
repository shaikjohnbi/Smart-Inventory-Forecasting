import pandas as pd
from sqlalchemy import create_engine

# LOAD PROCESSED DATASET

df = pd.read_csv(
    "data/processed/retail_sales_integrated.csv.gz",
    compression="gzip",
    low_memory=False
)

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)

# CREATE SQLITE DATABASE

engine = create_engine(
    "sqlite:///data/retail_inventory.db"
)

# LOAD DATA INTO DATABASE

df.to_sql(
    "retail_sales",
    engine,
    if_exists="replace",
    index=False,
    chunksize=50000
)

print("\nData successfully loaded into SQL database!")
# VERIFY DATABASE RECORDS

from sqlalchemy import text

with engine.connect() as connection:
    result = connection.execute(
        text("SELECT COUNT(*) FROM retail_sales")
    )

    total_records = result.scalar()

print("\n--- DATABASE VERIFICATION ---")
print("Total records in SQL database:", total_records)