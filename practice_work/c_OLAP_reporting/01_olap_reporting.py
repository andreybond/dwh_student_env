#!/usr/bin/env python3
"""
OLAP Reporting Script

This script connects to the OLAP database and executes several queries to produce
analytical reports that help identify anomalies, peculiarities, or data quality issues
in the integrated OLAP data built from the OLTP source and external CSV.

Reports include:
  - Customer quality checks (missing emails, null registration dates)
  - Sales performance by store
  - Outlier sales detection
  - Promotion analysis (promotions with little or no sales)
  - Summary counts for dimensions and facts

Ensure the following environment variables are set:
  POSTGRES_HOST     (default: pgsql)
  POSTGRES_PORT     (default: 5432)
  POSTGRES_USER     (default: dwh_user)
  POSTGRES_PASSWORD (default: dwh_pass)
  OLAP_DB           (default: olap_db)
  
Usage:
  python3 01_olap_reporting.py
"""

import os
import psycopg2

def get_connection():
    host = os.getenv('POSTGRES_HOST', 'pgsql')
    port = os.getenv('POSTGRES_PORT', '5432')
    user = os.getenv('POSTGRES_USER', 'dwh_user')
    password = os.getenv('POSTGRES_PASSWORD', 'dwh_pass')
    dbname = os.getenv('OLAP_DB', 'olap_db')
    conn_str = f"host={host} port={port} dbname={dbname} user={user} password={password}"
    return psycopg2.connect(conn_str)

def run_query(cur, query, desc):
    print("\n=== " + desc + " ===")
    cur.execute(query)
    rows = cur.fetchall()
    for row in rows:
        print(row)

def main():
    try:
        conn = get_connection()
        cur = conn.cursor()
        print("Connected to OLAP database.")

        # 1. Overall Counts: Dimensions and Facts
        run_query(cur,
            "SELECT 'dim_customer', COUNT(*) FROM dim_customer "
            "UNION ALL "
            "SELECT 'fact_sales', COUNT(*) FROM fact_sales "
            "UNION ALL "
            "SELECT 'dim_store', COUNT(*) FROM dim_store "
            "UNION ALL "
            "SELECT 'dim_product', COUNT(*) FROM dim_product;",
            "Overall record counts in key tables"
        )

        # 2. Customer Data Quality: Check for missing emails and registration dates
        run_query(cur,
            "SELECT COUNT(*) FROM dim_customer WHERE email IS NULL;",
            "Count of customers with missing/invalid email addresses"
        )
        run_query(cur,
            "SELECT COUNT(*) FROM dim_customer WHERE registration_date IS NULL;",
            "Count of customers with missing registration dates"
        )

        # 3. Sales Performance by Store: Total sales amounts per store
        run_query(cur,
            "SELECT s.store_id, s.store_name, SUM(f.extended_sales_dollar_amount) AS total_sales "
            "FROM fact_sales f "
            "JOIN dim_store s ON f.store_id = s.store_id "
            "GROUP BY s.store_id, s.store_name "
            "ORDER BY total_sales DESC;",
            "Total sales by store (ordered descending)"
        )

        # 4. Outlier Sales Detection: Sales with unusually high gross profit
        run_query(cur,
            "SELECT sale_id, extended_gross_profit_dollar_amount "
            "FROM fact_sales "
            "WHERE extended_gross_profit_dollar_amount > (SELECT AVG(extended_gross_profit_dollar_amount) * 3 FROM fact_sales) "
            "ORDER BY extended_gross_profit_dollar_amount DESC;",
            "Sales with gross profit > 3x average (potential outliers)"
        )

        # 5. Promotion Analysis: Identify promotions with low sales count
        run_query(cur,
            "SELECT p.promotion_id, p.promotion_name, COUNT(f.sale_id) AS sales_count "
            "FROM dim_promotion p "
            "LEFT JOIN fact_sales f ON p.promotion_id = f.promotion_id "
            "GROUP BY p.promotion_id, p.promotion_name "
            "HAVING COUNT(f.sale_id) < 5 "
            "ORDER BY sales_count ASC;",
            "Promotions with fewer than 5 associated sales (possible issues)"
        )

        # 6. Date Dimension Coverage: Check earliest and latest dates in fact_sales
        run_query(cur,
            "SELECT MIN(sale_date), MAX(sale_date) FROM fact_sales;",
            "Date range in sales fact table"
        )

        # 7. Inventory Transactions Summary
        run_query(cur,
            "SELECT warehouse_id, COUNT(*) AS trans_count, SUM(inv_trans_dollar_amount) AS total_trans_amount "
            "FROM fact_inventory "
            "GROUP BY warehouse_id "
            "ORDER BY total_trans_amount DESC;",
            "Inventory transactions summarized by warehouse"
        )

        cur.close()
        conn.close()
        print("\nReporting complete.")

    except Exception as e:
        print("An error occurred during reporting:")
        print(e)

if __name__ == "__main__":
    main()
