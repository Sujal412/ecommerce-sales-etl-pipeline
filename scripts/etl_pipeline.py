"""
etl_pipeline.py
ETL Pipeline: Extract raw sales data, Transform/clean it, Load the clean result.
"""

import pandas as pd
import time


RAW_DATA_PATH = "data/raw_sales_data.csv"
CLEAN_DATA_PATH = "output/clean_sales_data.csv"


def extract(path):
    print("Step 1: Extracting data...")
    df = pd.read_csv(path)
    print(f"  Loaded {len(df):,} rows")
    return df


def transform(df):
    print("Step 2: Transforming data...")
    start_rows = len(df)

    # 1. Drop exact duplicate rows
    df = df.drop_duplicates()

    # 2. Fix missing customer names
    df["customer_name"] = df["customer_name"].fillna("Unknown Customer")

    # 3. Fix missing product categories
    df["product_category"] = df["product_category"].fillna("Uncategorized")

    # 4. Convert order_date column to a proper date type
    df["order_date"] = pd.to_datetime(df["order_date"])

    # 5. Add useful derived columns for analysis
    df["order_year"] = df["order_date"].dt.year
    df["order_month"] = df["order_date"].dt.month

    # 6. Remove any rows with impossible/invalid values
    df = df[df["quantity"] > 0]
    df = df[df["unit_price"] > 0]

    end_rows = len(df)
    removed = start_rows - end_rows
    reduction_pct = (removed / start_rows) * 100

    print(f"  Rows before cleaning: {start_rows:,}")
    print(f"  Rows after cleaning:  {end_rows:,}")
    print(f"  Reduction from cleaning: {reduction_pct:.2f}%")

    return df


def load(df, path):
    print("Step 3: Loading (saving) clean data...")
    df.to_csv(path, index=False)
    print(f"  Saved clean data to {path}")


def main():
    start_time = time.time()

    df = extract(RAW_DATA_PATH)
    df_clean = transform(df)
    load(df_clean, CLEAN_DATA_PATH)

    elapsed = time.time() - start_time
    print(f"\nPipeline finished in {elapsed:.2f} seconds")


if __name__ == "__main__":
    main()