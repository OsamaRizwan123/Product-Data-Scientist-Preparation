"""Analyze synthetic sales directly from CSV using DuckDB."""
from pathlib import Path
import duckdb

csv_path = Path(__file__).with_name("sales.csv")
con = duckdb.connect()

monthly_sql = """
SELECT
    strftime(CAST(order_date AS DATE), '%Y-%m') AS month,
    category,
    SUM(quantity * unit_price) AS revenue
FROM read_csv_auto(?, header=true)
GROUP BY 1, 2
ORDER BY category, month
"""

results = con.execute(monthly_sql, [str(csv_path)]).fetchall()
print("Monthly category revenue")
for month, category, revenue in results:
    print(f"{month} | {category:12} | {revenue:,.2f}")

comparison_sql = """
WITH monthly AS (
    SELECT
        category,
        strftime(CAST(order_date AS DATE), '%Y-%m') AS month,
        SUM(quantity * unit_price) AS revenue
    FROM read_csv_auto(?, header=true)
    GROUP BY 1, 2
)
SELECT
    category,
    SUM(CASE WHEN month = '2026-01' THEN revenue ELSE 0 END) AS jan_revenue,
    SUM(CASE WHEN month = '2026-02' THEN revenue ELSE 0 END) AS feb_revenue,
    ROUND(
        100.0 * (
            SUM(CASE WHEN month = '2026-02' THEN revenue ELSE 0 END)
            - SUM(CASE WHEN month = '2026-01' THEN revenue ELSE 0 END)
        ) / NULLIF(SUM(CASE WHEN month = '2026-01' THEN revenue ELSE 0 END), 0),
        1
    ) AS pct_change
FROM monthly
GROUP BY category
ORDER BY pct_change
"""
print("\nJanuary to February change")
for category, jan, feb, pct in con.execute(comparison_sql, [str(csv_path)]).fetchall():
    print(f"{category:12} | {jan:,.2f} -> {feb:,.2f} | {pct:+.1f}%")
