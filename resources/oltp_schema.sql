-- Schema: retail_oltp

-- Store master data
CREATE TABLE store (
    store_id SERIAL PRIMARY KEY,
    store_number VARCHAR(10) UNIQUE NOT NULL,
    store_name VARCHAR(100),
    store_district VARCHAR(50),
    store_region VARCHAR(100)
);

-- Product master data
CREATE TABLE product (
    product_id SERIAL PRIMARY KEY,
    sku_number VARCHAR(50) UNIQUE NOT NULL,
    product_description VARCHAR(255),
    brand_description VARCHAR(100),
    category_description VARCHAR(50)
);

-- Promotion master data
CREATE TABLE promotion (
    promotion_id SERIAL PRIMARY KEY,
    promotion_code VARCHAR(20) UNIQUE NOT NULL,
    promotion_name VARCHAR(100),
    promotion_media_type VARCHAR(50),
    promotion_begin_date DATE
);

-- Cashier master data
CREATE TABLE cashier (
    cashier_id SERIAL PRIMARY KEY,
    cashier_employee_id VARCHAR(20) UNIQUE NOT NULL,
    cashier_name VARCHAR(100)
);

-- Payment method master data
CREATE TABLE payment_method (
    payment_method_id SERIAL PRIMARY KEY,
    payment_method_description VARCHAR(50),
    payment_method_group VARCHAR(50)
);

-- Retail Sales fact table (OLTP source)
CREATE TABLE retail_sales (
    sale_id SERIAL PRIMARY KEY,
    sale_date DATE NOT NULL,
    store_id INTEGER REFERENCES store(store_id),
    product_id INTEGER REFERENCES product(product_id),
    promotion_id INTEGER REFERENCES promotion(promotion_id),
    cashier_id INTEGER REFERENCES cashier(cashier_id),
    payment_method_id INTEGER REFERENCES payment_method(payment_method_id),
    pos_transaction_number INTEGER,
    sales_quantity INTEGER,
    regular_unit_price NUMERIC(10,2),
    discount_unit_price NUMERIC(10,2),
    net_unit_price NUMERIC(10,2),
    extended_discount_dollar_amount NUMERIC(10,2),
    extended_sales_dollar_amount NUMERIC(10,2),
    extended_cost_dollar_amount NUMERIC(10,2),
    extended_gross_profit_dollar_amount NUMERIC(10,2)
);

-- Factless fact table for Promotion Coverage
CREATE TABLE promotion_coverage (
    pc_id SERIAL PRIMARY KEY,
    sale_date DATE NOT NULL,
    store_id INTEGER REFERENCES store(store_id),
    product_id INTEGER REFERENCES product(product_id),
    promotion_id INTEGER REFERENCES promotion(promotion_id),
    promotion_count INTEGER DEFAULT 1
);

-- Warehouse master data
CREATE TABLE warehouse (
    warehouse_id SERIAL PRIMARY KEY,
    warehouse_number VARCHAR(10) UNIQUE NOT NULL,
    warehouse_name VARCHAR(100),
    warehouse_address VARCHAR(255),
    warehouse_city VARCHAR(100),
    warehouse_city_state VARCHAR(100),
    warehouse_state VARCHAR(50),
    warehouse_zip VARCHAR(10),
    warehouse_zone VARCHAR(50),
    warehouse_total_square_footage NUMERIC(12,2)
);

-- Inventory transaction type master data
CREATE TABLE inventory_transaction_type (
    inv_trans_type_id SERIAL PRIMARY KEY,
    inv_trans_type_description VARCHAR(100)
);

-- Warehouse Inventory Transaction fact table
CREATE TABLE inventory_transaction (
    inv_trans_id SERIAL PRIMARY KEY,
    trans_date DATE NOT NULL,
    product_id INTEGER REFERENCES product(product_id),
    warehouse_id INTEGER REFERENCES warehouse(warehouse_id),
    inv_trans_type_id INTEGER REFERENCES inventory_transaction_type(inv_trans_type_id),
    inv_trans_number INTEGER,
    inv_trans_dollar_amount NUMERIC(10,2)
);
