#!/usr/bin/env python3
"""
This script creates analytical views in the OLAP database using advanced SQL grouping constructs.
Views created:
  - vw_sales_rollup: Aggregates sales data using ROLLUP.
  - vw_sales_cube: Aggregates sales data using CUBE.
  - vw_sales_groupings: Aggregates sales data using GROUPING SETS.

Ensure that the following environment variables are set:
  POSTGRES_HOST     (default: pgsql)
  POSTGRES_PORT     (default: 5432)
  POSTGRES_USER     (default: dwh_user)
  POSTGRES_PASSWORD (default: dwh_pass)
  OLAP_DB           (default: olap_db)

Usage:
  python3 create_views.py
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

def create_view(cursor, view_name, sql):
    try:
        cursor.execute(sql)
        print(f"View '{view_name}' created successfully.")
    except Exception as e:
        print(f"Error creating view '{view_name}': {e}")

def main():
    try:
        conn = get_connection()
        conn.autocommit = True
        cur = conn.cursor()
        print("Connected to OLAP database.")

        # Create view using ROLLUP
        view_rollup = """
        CREATE OR REPLACE VIEW vw_sales_rollup AS
        SELECT
            store_id,
            product_id,
            promotion_id,
            SUM(extended_sales_dollar_amount) AS total_sales,
            GROUPING(store_id) AS grp_store,
            GROUPING(product_id) AS grp_product,
            GROUPING(promotion_id) AS grp_promotion
        FROM fact_sales
        GROUP BY ROLLUP (store_id, product_id, promotion_id);
        """
        create_view(cur, "vw_sales_rollup", view_rollup)

        # Create view using CUBE
        view_cube = """
        CREATE OR REPLACE VIEW vw_sales_cube AS
        SELECT
            store_id,
            product_id,
            promotion_id,
            SUM(extended_sales_dollar_amount) AS total_sales,
            GROUPING(store_id) AS grp_store,
            GROUPING(product_id) AS grp_product,
            GROUPING(promotion_id) AS grp_promotion
        FROM fact_sales
        GROUP BY CUBE (store_id, product_id, promotion_id);
        """
        create_view(cur, "vw_sales_cube", view_cube)

        # Create view using GROUPING SETS
        view_groupings = """
        CREATE OR REPLACE VIEW vw_sales_groupings AS
        SELECT
            store_id,
            product_id,
            promotion_id,
            SUM(extended_sales_dollar_amount) AS total_sales
        FROM fact_sales
        GROUP BY GROUPING SETS (
            (store_id, product_id, promotion_id),  -- full detail
            (store_id, product_id),                -- by store and product
            (store_id),                            -- by store only
            ()                                     -- overall total
        );
        """
        create_view(cur, "vw_sales_groupings", view_groupings)

        cur.close()
        conn.close()
        print("All views have been created successfully.")
    except Exception as e:
        print("An error occurred while creating views:")
        print(e)

if __name__ == "__main__":
    main()
