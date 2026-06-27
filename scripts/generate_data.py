"""
generate_data.py
Generates a fake e-commerce sales dataset for the ETL pipeline project.
"""

import pandas as pd
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()
Faker.seed(42)
random.seed(42)

NUM_RECORDS = 100_000
NUM_CUSTOMERS = 8_000

# Pre-generate a fixed pool of customers so they can repeat across orders.
# City/state belong to the customer, not the order, since a person doesn't
# change cities between online purchases.
CUSTOMER_POOL = [
    {
        "name": fake.name(),
        "email": fake.email(),
        "city": fake.city(),
        "state": fake.state(),
    }
    for _ in range(NUM_CUSTOMERS)
]

CATEGORIES = ["Electronics", "Clothing", "Home & Kitchen", "Books",
              "Beauty", "Sports", "Toys", "Grocery"]

PAYMENT_METHODS = ["Credit Card", "Debit Card", "UPI", "Net Banking", "Cash on Delivery"]

START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2024, 12, 31)


def random_date(start, end):
    delta = end - start
    random_days = random.randint(0, delta.days)
    return start + timedelta(days=random_days)


def generate_row(order_id):
    quantity = random.randint(1, 5)
    unit_price = round(random.uniform(5, 500), 2)

    # Pick an existing customer from the pool (so customers repeat across orders)
    customer = random.choice(CUSTOMER_POOL)

    # Intentionally inject a few messy/missing values to make cleaning meaningful
    customer_name = customer["name"] if random.random() > 0.02 else None
    category = random.choice(CATEGORIES) if random.random() > 0.01 else None

    return {
        "order_id": order_id,
        "order_date": random_date(START_DATE, END_DATE).strftime("%Y-%m-%d"),
        "customer_name": customer_name,
        "customer_email": customer["email"],
        "product_category": category,
        "quantity": quantity,
        "unit_price": unit_price,
        "total_amount": round(quantity * unit_price, 2),
        "payment_method": random.choice(PAYMENT_METHODS),
        "city": customer["city"],
        "state": customer["state"],
    }


def main():
    print(f"Generating {NUM_RECORDS:,} fake sales records...")
    rows = [generate_row(i) for i in range(1, NUM_RECORDS + 1)]
    df = pd.DataFrame(rows)

    # Inject duplicate rows (simulates double-submitted orders, a common real bug)
    duplicate_sample = df.sample(frac=0.03, random_state=42)
    df = pd.concat([df, duplicate_sample], ignore_index=True)

    # Inject a few invalid rows (simulates bad data entry / refund glitches)
    invalid_indices = df.sample(frac=0.01, random_state=99).index
    df.loc[invalid_indices, "quantity"] = -1
    df.loc[invalid_indices[:len(invalid_indices)//2], "unit_price"] = -10

    # Shuffle so duplicates aren't all clumped at the end
    df = df.sample(frac=1, random_state=7).reset_index(drop=True)

    output_path = "data/raw_sales_data.csv"
    df.to_csv(output_path, index=False)
    print(f"Done! Saved to {output_path}")
    print(f"Shape: {df.shape[0]:,} rows x {df.shape[1]} columns")


if __name__ == "__main__":
    main()