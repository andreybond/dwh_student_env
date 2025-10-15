"""
Module: inventory_turnover_report_template
Description:
    This is a template for retrieving and visualizing inventory turnover patterns.
    Your task is to complete the SQL queries where indicated.

    The function `get_inventory_turnover_data()` should retrieve total sales quantity per product
    and total inventory transaction details (transaction count and total inventory amount)
    by merging two queries. Ensure that the final output structure remains unchanged.

    The function `generate_inventory_turnover_chart()` is already implemented
    and should not be modified. When executed as a script, the module should fetch the data,
    print it, and generate the corresponding scatter plot.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
# Import database connection utility (ensure these are correctly implemented)
from connection_util import get_engine, ROOT_PATH

def get_inventory_turnover_data() -> list:
    """
    Retrieves and merges sales and inventory data per product.
    
    Two queries are executed:
      - One aggregates total sales quantity per product from fact_sales.
      - The other aggregates inventory transaction count and total transaction amount per product from fact_inventory.
      
    The results are merged on product_id (inner join) and returned as a list of tuples.
    
    Returns:
        list: A list of tuples where each tuple contains:
              (product_id, total_quantity, trans_count, total_inv_amount)
    """
    engine = get_engine()
    
    # Complete the SQL query below where indicated
    query_sales = """
    SELECT product_id, <YOUR CODE HERE> AS total_quantity
    FROM fact_sales <YOUR CODE HERE>
    """
    
    # Complete the SQL query below where indicated
    query_inventory = """
    SELECT product_id, <YOUR CODE HERE> AS trans_count, <YOUR CODE HERE> AS total_inv_amount
    FROM fact_inventory <YOUR CODE HERE>
    """
    
    df_sales = pd.read_sql(query_sales, engine)
    df_inv = pd.read_sql(query_inventory, engine)
    
    engine.dispose()
    
    # Merge the two DataFrames on product_id.
    df = pd.merge(df_sales, df_inv, on='product_id', how='inner')
    
    return list(df.itertuples(index=False, name=None))

def generate_inventory_turnover_chart(data: list) -> None:
    """
    Generates a scatter plot of inventory turnover patterns by product and saves it as an image.
    """
    if not data:
        print("No inventory turnover data available to plot.")
        return
    
    total_quantity = [row[1] for row in data]
    total_inv_amount = [row[3] for row in data]
    
    plt.figure(figsize=(8, 6))
    plt.scatter(total_quantity, total_inv_amount, alpha=0.5)
    plt.xlabel('Total Sales Quantity')
    plt.ylabel('Total Inventory Transaction Amount')
    plt.title('Inventory Turnover Patterns by Product')
    plt.tight_layout()
    
    image_path = os.path.join(ROOT_PATH, '09_report_inventory_turnover.png')
    plt.savefig(image_path)
    plt.close()
    print(f"Inventory turnover chart saved to: {image_path}")

def main():
    # Retrieve the merged inventory turnover data.
    data = get_inventory_turnover_data()
    
    # Print a summary of the data.
    print("Inventory Turnover Data (product_id, total_quantity, trans_count, total_inv_amount):")
    for record in data:
        print(record)
    
    # Generate and save the scatter plot.
    generate_inventory_turnover_chart(data)

if __name__ == "__main__":
    main()