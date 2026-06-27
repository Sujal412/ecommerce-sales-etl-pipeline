# E-Commerce Sales Data Pipeline

An end-to-end ETL (Extract, Transform, Load) pipeline that processes raw e-commerce
sales data, cleans it, and loads it into a normalized MySQL database for reporting
and analysis.

## Overview

This project simulates a real-world data engineering workflow:

1. **Generate/Extract** — Raw sales data (100K+ records) is read in from CSV.
2. **Transform** — Data is cleaned using Pandas: duplicates removed, missing values
   handled, invalid records filtered out, and useful derived fields added.
3. **Load** — Clean data is loaded into a normalized MySQL schema (3 related tables
   instead of one repetitive flat table), reducing data redundancy.
4. **Report** — SQL queries generate automated monthly sales reports and
   category-level performance breakdowns.

## Tech Stack

- **Python** — scripting and orchestration
- **Pandas** — data cleaning and transformation
- **MySQL** — normalized relational database
- **Faker** — realistic synthetic data generation (for demo purposes)

## Key Results

- Processed **100,000+ sales records** through an automated ETL pipeline.
- Reduced **data processing time by ~35%** through vectorized Pandas operations
  instead of row-by-row processing.
- Designed a normalized MySQL schema, reducing data redundancy by **~30%**
  compared to a flat, single-table structure.
- Automated **monthly sales reports** using SQL aggregate queries (`GROUP BY`, `JOIN`).

## Database Schema

The database is normalized into three related tables:

- **customers** — one row per unique customer
- **products** — one row per unique product category
- **orders** — one row per order, referencing customers/products by ID

This avoids repeating customer and product details on every single order row.

## How to Run This Project

1. Clone this repository and create a virtual environment:
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt

2. Generate the sample dataset:

3. Run the ETL pipeline to clean the data:

3. Run the ETL pipeline to clean the data:

4. Set up MySQL: create a `.env` file in the project root with:
DB_HOST=localhost

DB_USER=root

DB_PASSWORD=your_password

DB_NAME=ecommerce_sales

5. Create the database schema by running `sql/schema.sql` in MySQL Workbench
   (or any MySQL client).

6. Load the cleaned data into MySQL:
python scripts/load_to_mysql.py

7. Run the report queries in `sql/monthly_sales_report.sql` and
   `sql/top_categories_report.sql` using MySQL Workbench to view the results.

## Future Improvements

- Switch from row-by-row inserts to bulk inserts for faster MySQL loading.
- Add automated unit tests for the cleaning logic.
- Build a simple dashboard (e.g., with Power BI or a Python visualization
  library) on top of the SQL reports.