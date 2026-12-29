# DuckDB: Sales Analysis Without a Database Server

A small, reproducible hands-on experiment using **synthetic retail data** to see where an open-source SQL engine adds value beyond a one-off chat analysis.

## Business question
Which sales categories contributed the most revenue, and which declined from January to February?

## Why use DuckDB?
DuckDB reads CSV and Parquet files with SQL and runs locally. This is useful for repeatable transformations, joins, and analysis without deploying a database server. An AI assistant can help write and review the SQL, but DuckDB executes it.

## Run
1. Install Python 3.10+.
2. Install the dependency: `pip install -r requirements.txt`
3. Run: `python analyze_sales.py`

The script reads `sales.csv` directly, calculates category revenue, and compares months. All data is invented for demonstration. No work or personal data is used.

## Expected takeaway
January vs February changes:
- Electronics: 900 -> 750 (-16.7%)
- Groceries: 300 -> 420 (+40.0%)
- Home: 400 -> 600 (+50.0%)

**Do not infer causation from these totals.** To explain *why* a category declined, investigate volume, price, customer mix, refunds, and seasonality.

## Original project
DuckDB: https://github.com/duckdb/duckdb
Documentation: https://duckdb.org/docs/
