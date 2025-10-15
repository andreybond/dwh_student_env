"""
Module: multidimensional_summary_report_template
Description:
    This is a template for retrieving and storing a multidimensional aggregated sales summary using SQL ROLLUP.
    Your task is to complete the SQL query where indicated.

    The function `get_multidimensional_summary()` should:
    - Retrieve the top 3 stores and top 10 best-selling products.
    - Use ROLLUP to aggregate sales data at different levels (store, product, promotion).
    - Ensure subtotal rows are labeled properly using COALESCE().
    - Limit the dataset to a maximum of 100 records.

    The function `save_multidimensional_summary()` is already implemented
    and should not be modified. When executed as a script, the module should fetch the data,
    print it, and save it as a CSV file.
"""

import os
import pandas as pd
from connection_util import get_engine, ROOT_PATH

def get_multidimensional_summary(limit_products: int = 10, max_records: int = 100) -> pd.DataFrame:
    """
    Retrieves an aggregated sales summary using SQL ROLLUP, focusing on the top 3 stores and their top-selling products.

    Parameters:
        limit_products (int): The number of top-selling products to include (default: 10).
        max_records (int): The maximum number of records in the final dataset (default: 100).

    Returns:
        pd.DataFrame: A DataFrame containing aggregated sales data.
    """
    engine = get_engine()
    
    # Complete the SQL query below where indicated
    query = f"""
    WITH top_stores AS (
        -- Selects the top 3 stores based on total sales
        SELECT store_id
        FROM fact_sales <YOUR CODE HERE>
    ),
    top_products AS (
        -- Selects the top {limit_products} products based on total sales
        SELECT product_id
        FROM fact_sales <YOUR CODE HERE>
    )
    SELECT 
        COALESCE(CAST(f.store_id AS TEXT), 'TOTAL (All Stores)') AS store_id,
        COALESCE(CAST(f.product_id AS TEXT), 'TOTAL (All Products)') AS product_id,
        COALESCE(CAST(f.promotion_id AS TEXT), 'TOTAL (All Promotions)') AS promotion_id,
        <YOUR CODE HERE> AS total_sales
    FROM fact_sales f
    JOIN top_stores ts ON f.store_id = <YOUR CODE HERE>
    JOIN top_products tp ON f.product_id = <YOUR CODE HERE>
    GROUP BY ROLLUP(<YOUR CODE HERE>)
    ORDER BY store_id NULLS LAST, product_id NULLS LAST, promotion_id NULLS LAST, total_sales DESC
    LIMIT {max_records};
    """
    
    df = pd.read_sql(query, engine)
    engine.dispose()
    return df

def save_multidimensional_summary(df: pd.DataFrame) -> None:
    """
    Saves the multidimensional sales summary as a CSV file for further analysis.
    """
    if df.empty:
        print("No data available to save.")
        return
    
    output_path = os.path.join(ROOT_PATH, 'o_report_multidimensional_summary.csv')
    df.to_csv(output_path, index=False)
    print(f"✅ Multidimensional summary saved to: {output_path}")

def main():
    """
    Main function to retrieve and save the multidimensional sales summary.
    """
    df = get_multidimensional_summary()
    print("📊 Multidimensional Sales Summary (Top 10 Rows):")
    print(df.head(10))
    save_multidimensional_summary(df)

if __name__ == "__main__":
    main()
