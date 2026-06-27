"""
load_to_mysql.py
Loads cleaned sales data into the normalized MySQL schema
(customers, products, orders tables).
"""

import pandas as pd
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

CLEAN_DATA_PATH = "output/clean_sales_data.csv"


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
    )


def load_customers(df, cursor):
    print("Loading customers...")
    unique_customers = df[["customer_name", "customer_email", "city", "state"]].drop_duplicates()

    customer_id_map = {}
    for _, row in unique_customers.iterrows():
        cursor.execute(
            "INSERT INTO customers (customer_name, customer_email, city, state) VALUES (%s, %s, %s, %s)",
            (row["customer_name"], row["customer_email"], row["city"], row["state"])
        )
        customer_id_map[row["customer_email"]] = cursor.lastrowid

    print(f"  Inserted {len(unique_customers):,} unique customers")
    return customer_id_map


def load_products(df, cursor):
    print("Loading products...")
    unique_categories = df["product_category"].drop_duplicates()

    product_id_map = {}
    for category in unique_categories:
        cursor.execute(
            "INSERT INTO products (product_category) VALUES (%s)",
            (category,)
        )
        product_id_map[category] = cursor.lastrowid

    print(f"  Inserted {len(unique_categories):,} unique product categories")
    return product_id_map


def load_orders(df, cursor, customer_id_map, product_id_map):
    print("Loading orders...")
    count = 0
    for _, row in df.iterrows():
        customer_id = customer_id_map[row["customer_email"]]
        product_id = product_id_map[row["product_category"]]

        cursor.execute(
            """INSERT INTO orders
               (order_id, customer_id, product_id, quantity, unit_price,
                total_amount, payment_method, order_date)
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s)""",
            (
                int(row["order_id"]), customer_id, product_id,
                int(row["quantity"]), float(row["unit_price"]),
                float(row["total_amount"]), row["payment_method"],
                row["order_date"]
            )
        )
        count += 1
        if count % 20000 == 0:
            print(f"  Inserted {count:,} orders so far...")

    print(f"  Inserted {count:,} total orders")


def main():
    df = pd.read_csv(CLEAN_DATA_PATH)

    conn = get_connection()
    cursor = conn.cursor()

    customer_id_map = load_customers(df, cursor)
    product_id_map = load_products(df, cursor)
    load_orders(df, cursor, customer_id_map, product_id_map)

    conn.commit()
    cursor.close()
    conn.close()
    print("\nAll data loaded into MySQL successfully!")


if __name__ == "__main__":
    main()