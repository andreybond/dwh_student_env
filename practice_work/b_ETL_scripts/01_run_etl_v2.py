#!/usr/bin/env python3
"""
ETL Script to populate OLAP database star schemas by extracting data from the OLTP CSV files
and an external CSV file, performing necessary cleaning/normalizations, and loading the data
into the OLAP database.
 
Data Sources:
  - OLTP CSV files (dimensions and fact tables) in /workspace/resources/oltp/
  - External customers CSV in /workspace/resources/external/external_customers.csv
 
Assumptions:
  - OLTP data is largely well-formed.
  - External customer CSV has deliberate anomalies:
      • Extra whitespace in customer_id.
      • Inconsistent name casing.
      • Possibly missing last names.
      • Malformed email addresses (missing '@').
      • Registration dates in multiple formats (or even invalid dates).
      • Duplicate records.
 
The script also builds a common date dimension based on the minimum and maximum dates
across sales, promotions, inventory transactions, and customer registrations.
 
Environment variables (from your .env) are used for connecting to the OLAP database:
  POSTGRES_HOST (default: pgsql)
  POSTGRES_PORT (default: 5432)
  POSTGRES_USER (default: dwh_user)
  POSTGRES_PASSWORD (default: dwh_pass)
  OLAP_DB       (default: olap_db)   <-- must be set separately since POSTGRES_DB is for OLTP
"""

import os
import csv
import psycopg2
import re
from datetime import datetime, date, timedelta
from pathlib import Path
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn
from rich.console import Console

console = Console()

# ---------------
# Helper Functions
# ---------------

def parse_date(date_str):
    """
    Try parsing a date string using several expected formats.
    Return a date object if successful; otherwise, return None.
    """
    date_str = date_str.strip()
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%Y/%m/%d"):
        try:
            return datetime.strptime(date_str, fmt).date()
        except ValueError:
            continue
    return None

def clean_customer_row(row):
    """
    Clean a single customer record:
      - Strip extra whitespace from customer_id.
      - Standardize first and last names (title-case).
      - Validate email (must contain '@'; if not, set to None).
      - Parse the registration_date using multiple formats.
    """
    row['customer_id'] = row['customer_id'].strip()
    row['first_name'] = row['first_name'].strip().title()
    row['last_name'] = row['last_name'].strip().title() if row['last_name'].strip() else None
    email = row['email'].strip().lower()
    row['email'] = email if "@" in email else None
    row['registration_date'] = parse_date(row['registration_date'])
    return row

def load_external_customers(filepath):
    """
    Load and clean external customer data from CSV.
    Deduplicate records based on customer_id.
    """
    customers = []
    with open(filepath, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            cleaned = clean_customer_row(row)
            customers.append(cleaned)
    # Deduplicate: keep the first occurrence for each customer_id.
    unique_customers = {}
    for cust in customers:
        cid = cust['customer_id']
        if cid not in unique_customers:
            unique_customers[cid] = cust
    return list(unique_customers.values())

def load_csv_as_dicts(filepath):
    """Load CSV file and return a list of dictionaries."""
    with open(filepath, newline='') as f:
        reader = csv.DictReader(f)
        return list(reader)

def generate_date_dimension(min_date, max_date):
    """
    Generate rows for a date dimension table between min_date and max_date (inclusive).
    Each row includes calendar_date, day, month, year, quarter, day_name, month_name.
    """
    delta = max_date - min_date
    dates = []
    for i in range(delta.days + 1):
        d = min_date + timedelta(days=i)
        row = {
            'calendar_date': d,
            'day': d.day,
            'month': d.month,
            'year': d.year,
            'quarter': (d.month - 1) // 3 + 1,
            'day_name': d.strftime("%A"),
            'month_name': d.strftime("%B")
        }
        dates.append(row)
    return dates

# ---------------
# ETL Main Process
# ---------------

def main():
    with Progress(
        SpinnerColumn(),
        BarColumn(),
        TextColumn("[progress.description]{task.description}"),
        transient=True,
    ) as progress:
        # Define tasks for each major step
        task_ext_customers = progress.add_task("Loading external customer data...", total=1)
        task_oltp_csv = progress.add_task("Loading OLTP CSV files...", total=1)
        task_date_range = progress.add_task("Determining overall date range...", total=1)
        task_date_dim = progress.add_task("Generating date dimension...", total=1)
        task_db_connect = progress.add_task("Connecting to OLAP database...", total=1)
        task_insert_dims = progress.add_task("Inserting dimensions...", total=1)
        task_insert_facts = progress.add_task("Inserting fact tables...", total=1)
        
        base_oltp = Path("/workspace/resources/oltp")
        base_external = Path("/workspace/resources/external")
        
        # OLTP dimensions and fact files.
        file_store = base_oltp / "store.csv"
        file_product = base_oltp / "product.csv"
        file_promotion = base_oltp / "promotion.csv"
        file_cashier = base_oltp / "cashier.csv"
        file_payment_method = base_oltp / "payment_method.csv"
        file_warehouse = base_oltp / "warehouse.csv"
        file_inv_trans_type = base_oltp / "inventory_transaction_type.csv"
        file_retail_sales = base_oltp / "retail_sales.csv"
        file_inventory_trans = base_oltp / "inventory_transaction.csv"
        
        # External customers file.
        file_external_customers = base_external / "external_customers.csv"
        
        # 1. Load External Customer Data.
        customers = load_external_customers(file_external_customers)
        console.log(f"[bold green]Loaded {len(customers)} unique external customer records.[/bold green]")
        progress.update(task_ext_customers, advance=1)
        
        # 2. Load OLTP CSV files.
        stores = load_csv_as_dicts(file_store)
        products = load_csv_as_dicts(file_product)
        promotions = load_csv_as_dicts(file_promotion)
        cashiers = load_csv_as_dicts(file_cashier)
        payment_methods = load_csv_as_dicts(file_payment_method)
        warehouses = load_csv_as_dicts(file_warehouse)
        inv_trans_types = load_csv_as_dicts(file_inv_trans_type)
        retail_sales = load_csv_as_dicts(file_retail_sales)
        inventory_trans = load_csv_as_dicts(file_inventory_trans)
        progress.update(task_oltp_csv, advance=1)
        
        # 3. Determine overall date range for retail_sales (sale_date), promotions (?), inventory_trans (trans_date), customers (registration_date)
        dates_list = []
        for row in retail_sales:
            try:
                d = datetime.strptime(row['sale_date'], "%Y-%m-%d").date()
                dates_list.append(d)
            except Exception:
                pass
        # YOUR CODE HERE OF THE OTHER TABLE
        # YOUR CODE HERE OF THE OTHER TABLE
        # YOUR CODE HERE OF THE OTHER TABLE
        
        if not dates_list:
            console.log("[bold red]No valid dates found in source data. Exiting.[/bold red]")
            return
        
        overall_min_date = min(dates_list)
        overall_max_date = max(dates_list)
        console.log(f"[bold blue]Overall date range: {overall_min_date} to {overall_max_date}[/bold blue]")
        progress.update(task_date_range, advance=1)
        
        # 4. Generate Date Dimension.
        dim_dates = generate_date_dimension(overall_min_date, overall_max_date)
        progress.update(task_date_dim, advance=1)
        
        # 5. Connect to OLAP Database.
        OLAP_HOST = os.getenv('POSTGRES_HOST', 'pgsql')
        OLAP_PORT = os.getenv('POSTGRES_PORT', '5432')
        OLAP_USER = os.getenv('POSTGRES_USER', 'dwh_user')
        OLAP_PASSWORD = os.getenv('POSTGRES_PASSWORD', 'dwh_pass')
        OLAP_DB = os.getenv('OLAP_DB', 'olap_db')
        
        conn_str = f"host={OLAP_HOST} port={OLAP_PORT} dbname={OLAP_DB} user={OLAP_USER} password={OLAP_PASSWORD}"
        console.log("Connecting to OLAP database...")
        conn = psycopg2.connect(conn_str)
        cur = conn.cursor()
        progress.update(task_db_connect, advance=1)
        
        # 6. Insert Dimensions.
        def insert_dimension(table, columns, rows):
            if not rows:
                return
            placeholders = ", ".join(["%s"] * len(columns))
            col_names = ", ".join(columns)
            query = f"INSERT INTO {table} ({col_names}) VALUES ({placeholders})"
            data = []
            for r in rows:
                data.append(tuple(r[col] if col in r else r.get(col) for col in columns))
            cur.executemany(query, data)
            conn.commit()
            console.log(f"[green]Inserted {len(rows)} rows into {table}.[/green]")
        
        # Insert Date dimension.
        date_columns = ['calendar_date', 'day', 'month', 'year', 'quarter', 'day_name', 'month_name']
        for d in dim_dates:
            d['calendar_date'] = d['calendar_date'].isoformat()
        insert_dimension("dim_date", date_columns, dim_dates)
        
        insert_dimension("dim_store", ['store_id', 'store_number', 'store_name', 'store_district', 'store_region'], stores)
        insert_dimension("dim_product", ['product_id', 'sku_number', 'product_description', 'brand_description', 'category_description'], products)
        insert_dimension("dim_promotion", ['promotion_id', 'promotion_code', 'promotion_name', 'promotion_media_type', 'promotion_begin_date'], promotions)
        insert_dimension("dim_cashier", ['cashier_id', 'cashier_employee_id', 'cashier_name'], cashiers)
        insert_dimension("dim_payment_method", ['payment_method_id', 'payment_method_description', 'payment_method_group'], payment_methods)
        insert_dimension("dim_customer", ['customer_id', 'first_name', 'last_name', 'email', 'registration_date', 'record_source'], 
                         [dict(c, record_source="external_csv") for c in customers])
        insert_dimension("dim_warehouse", ['warehouse_id', 'warehouse_number', 'warehouse_name', 'warehouse_address',
                                           'warehouse_city', 'warehouse_city_state', 'warehouse_state',
                                           'warehouse_zip', 'warehouse_zone', 'warehouse_total_square_footage'], warehouses)
        insert_dimension("dim_inv_trans_type", ['inv_trans_type_id', 'inv_trans_type_description'], inv_trans_types)
        progress.update(task_insert_dims, advance=1)
        
        # 7. Insert Fact Tables.
        def convert_numeric(row, col):
            try:
                return float(row[col])
            except:
                return None
        
        fact_sales_rows = []
        for row in retail_sales:
            fact_sales_rows.append({
                'sale_id': int(row['sale_id']),
                'sale_date': row['sale_date'],
                'store_id': int(row['store_id']),
                'product_id': int(row['product_id']),
                'promotion_id': int(row['promotion_id']),
                'cashier_id': int(row['cashier_id']),
                'payment_method_id': int(row['payment_method_id']),
                'pos_transaction_number': int(row['pos_transaction_number']),
                'sales_quantity': int(row['sales_quantity']),
                'regular_unit_price': convert_numeric(row, 'regular_unit_price'),
                'discount_unit_price': convert_numeric(row, 'discount_unit_price'),
                'net_unit_price': convert_numeric(row, 'net_unit_price'),
                'extended_discount_dollar_amount': convert_numeric(row, 'extended_discount_dollar_amount'),
                'extended_sales_dollar_amount': convert_numeric(row, 'extended_sales_dollar_amount'),
                'extended_cost_dollar_amount': convert_numeric(row, 'extended_cost_dollar_amount'),
                'extended_gross_profit_dollar_amount': convert_numeric(row, 'extended_gross_profit_dollar_amount'),
                'customer_id': None
            })
        fact_sales_columns = ['sale_id', 'sale_date', 'store_id', 'product_id', 'promotion_id', 'cashier_id',
                              'payment_method_id', 'pos_transaction_number', 'sales_quantity', 'regular_unit_price',
                              'discount_unit_price', 'net_unit_price', 'extended_discount_dollar_amount',
                              'extended_sales_dollar_amount', 'extended_cost_dollar_amount', 'extended_gross_profit_dollar_amount',
                              'customer_id']
        insert_dimension("fact_sales", fact_sales_columns, fact_sales_rows)
        
        fact_inventory_rows = []
        for row in inventory_trans:
            fact_inventory_rows.append({
                'inv_trans_id': int(row['inv_trans_id']),
                'trans_date': row['trans_date'],
                'product_id': int(row['product_id']),
                'warehouse_id': int(row['warehouse_id']),
                'inv_trans_type_id': int(row['inv_trans_type_id']),
                'inv_trans_number': int(row['inv_trans_number']),
                'inv_trans_dollar_amount': convert_numeric(row, 'inv_trans_dollar_amount')
            })
        fact_inventory_columns = ['inv_trans_id', 'trans_date', 'product_id', 'warehouse_id', 
                                  'inv_trans_type_id', 'inv_trans_number', 'inv_trans_dollar_amount']
        insert_dimension("fact_inventory", fact_inventory_columns, fact_inventory_rows)
        progress.update(task_insert_facts, advance=1)
        
        # 8. Clean up.
        cur.close()
        conn.close()
        console.log("[bold green]ETL process completed successfully.[/bold green]")

if __name__ == "__main__":
    main()
