-- WARNING: This script drops the existing olap_db if it exists.
-- Run this script from a maintenance database (e.g., postgres) as a superuser.

-- Drop the existing database if it exists
DROP DATABASE IF EXISTS olap_db;

-- Create the new OLAP database
CREATE DATABASE olap_db;

-- Connect to the new database
\connect olap_db

-- Create the common Date Dimension
CREATE TABLE dim_date (
    date_id SERIAL PRIMARY KEY,
    calendar_date DATE UNIQUE NOT NULL,
    day INTEGER,
    month INTEGER,
    year INTEGER,
    quarter INTEGER,
    day_name VARCHAR(10),
    month_name VARCHAR(15)
);

-- Create the Store Dimension
CREATE TABLE dim_store (
    store_id INTEGER PRIMARY KEY,
    store_number VARCHAR(10),
    <YOUR CODE HERE>
);

-- Create the Product Dimension
CREATE TABLE dim_product (
    product_id INTEGER PRIMARY KEY,
    <YOUR CODE HERE>
);

-- Create the Promotion Dimension
CREATE TABLE dim_promotion (
    promotion_id INTEGER PRIMARY KEY,
    <YOUR CODE HERE>
);

-- Create the Cashier Dimension
CREATE TABLE dim_cashier (
    cashier_id INTEGER PRIMARY KEY,
    cashier_employee_id VARCHAR(20),
    cashier_name VARCHAR(100)
);

-- Create the Payment Method Dimension
CREATE TABLE dim_payment_method (
    payment_method_id INTEGER PRIMARY KEY,
    payment_method_description VARCHAR(50),
    payment_method_group VARCHAR(50)
);

-- Create the Customer Dimension (from external CSV)
CREATE TABLE dim_customer (
    customer_id VARCHAR(10) PRIMARY KEY,
    <YOUR CODE HERE>
    record_source VARCHAR(20) DEFAULT 'external_csv'
);

-- Create the Fact Sales table
CREATE TABLE fact_sales (
    sale_id INTEGER PRIMARY KEY,
    <YOUR CODE HERE>
    customer_id VARCHAR(10)
);

-- Create the Warehouse Dimension
CREATE TABLE dim_warehouse (
    warehouse_id INTEGER PRIMARY KEY,
    <YOUR CODE HERE>
    warehouse_total_square_footage NUMERIC(12,2)
);

-- Create the Inventory Transaction Type Dimension
CREATE TABLE dim_inv_trans_type (
    inv_trans_type_id INTEGER PRIMARY KEY,
    inv_trans_type_description VARCHAR(100)
);

-- Create the Fact Inventory table
CREATE TABLE fact_inventory (
    inv_trans_id INTEGER PRIMARY KEY,
    <YOUR CODE HERE>
    inv_trans_dollar_amount NUMERIC(10,2)
);
