"""
Module: product_performance_report_template
Description:
    This is a template for retrieving and visualizing product performance data.
    Your task is to complete the SQL queries where indicated.

    The functions get_top_20_product_performance() and get_bottom_20_product_performance()
    should connect to the database, aggregate total sales per product, and return the results as lists of tuples.
    Ensure that the final output structure remains unchanged.

    The functions generate_top_20_chart() and generate_bottom_20_chart() are already implemented
    and should not be modified. When executed as a script, the module should fetch the data, print it, 
    and generate the corresponding charts.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
# Import database connection utility (ensure these are correctly implemented)
from connection_util import get_engine, ROOT_PATH

def get_top_20_product_performance() -> list:
    """
    Retrieves the top 20 best-selling products by total sales.
    
    Returns:
        list: A list of tuples, where each tuple contains:
              - product_description (str): The product description.
              - total_sales (float): The aggregated sales for the product.
    """
    engine = get_engine()
    
    # Complete the SQL query below where indicated
    query = """
    SELECT p.product_description, SUM(f.extended_sales_dollar_amount) AS total_sales
    FROM fact_sales f <YOUR CODE HERE>
    """
    
    df = pd.read_sql(query, engine)
    engine.dispose()
    return list(df.itertuples(index=False, name=None))

def get_bottom_20_product_performance() -> list:
    """
    Retrieves the 20 worst-selling products by total sales.
    
    Returns:
        list: A list of tuples, where each tuple contains:
              - product_description (str): The product description.
              - total_sales (float): The aggregated sales for the product.
    """
    engine = get_engine()
    
    # Complete the SQL query below where indicated
    query = """
    SELECT p.product_description, SUM(f.extended_sales_dollar_amount) AS total_sales
    FROM fact_sales f <YOUR CODE HERE>
    """
    
    df = pd.read_sql(query, engine)
    engine.dispose()
    return list(df.itertuples(index=False, name=None))

def generate_top_20_chart(data: list) -> None:
    """
    Generates a horizontal bar chart for the top 20 best-selling products and saves it to a file.
    """
    product_descriptions = [t[0] for t in data]
    total_sales = [t[1] for t in data]
    
    plt.figure(figsize=(10,6))
    plt.barh(product_descriptions, total_sales, color='orange')
    plt.xlabel('Total Sales')
    plt.title('Top 20 Best-Selling Products')
    plt.gca().invert_yaxis()
    plt.tight_layout()
    
    image_path = os.path.join(ROOT_PATH, 'c_report_product_performance_top20.png')
    plt.savefig(image_path)
    print(f"Top 20 product chart saved to: {image_path}")

def generate_bottom_20_chart(data: list) -> None:
    """
    Generates a horizontal bar chart for the 20 worst-selling products and saves it to a file.
    """
    product_descriptions = [t[0] for t in data]
    total_sales = [t[1] for t in data]
    
    plt.figure(figsize=(10,6))
    plt.barh(product_descriptions, total_sales, color='orange')
    plt.xlabel('Total Sales')
    plt.title('20 Worst-Selling Products')
    plt.gca().invert_yaxis()
    plt.tight_layout()
    
    image_path = os.path.join(ROOT_PATH, 'c_report_product_performance_bottom20.png')
    plt.savefig(image_path)
    print(f"Bottom 20 product chart saved to: {image_path}")

def main():
    # Retrieve product performance data.
    top_20_data = get_top_20_product_performance()
    bottom_20_data = get_bottom_20_product_performance()
    
    # Print the results to the console.
    print("Top 20 Best-Selling Products:")
    for product_description, total_sales in top_20_data:
        print(f"{product_description}: ${total_sales:,.2f}")
    
    print("\n20 Worst-Selling Products:")
    for product_description, total_sales in bottom_20_data:
        print(f"{product_description}: ${total_sales:,.2f}")
    
    # Generate and save the charts.
    generate_top_20_chart(top_20_data)
    generate_bottom_20_chart(bottom_20_data)

if __name__ == "__main__":
    main()
