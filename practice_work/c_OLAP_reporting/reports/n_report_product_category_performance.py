"""
Module: product_category_performance_report_template
Description:
    This is a template for retrieving and visualizing product category performance.
    Your task is to complete the SQL query where indicated.

    The function `get_product_category_performance()` should connect to the database,
    retrieve total sales per product category, and return the results as a list of tuples.
    Ensure that the final output structure remains unchanged.

    The function `generate_product_category_chart()` is already implemented
    and should not be modified. When executed as a script, the module should fetch the data,
    print it, and generate the corresponding bar chart.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
# Import database connection utility (ensure these are correctly implemented)
from connection_util import get_engine, ROOT_PATH

def get_product_category_performance() -> list:
    """
    Retrieves total sales performance by product category.
    
    Executes a SQL query to aggregate total sales by product category, orders the results in descending order,
    and returns the results as a list of tuples.
    
    Returns:
        list: A list of tuples where each tuple contains:
              - category_description (str): The product category description.
              - total_sales (float): The aggregated total sales for that category.
    """
    engine = get_engine()
    
    # Complete the SQL query below where indicated
    query = """
    SELECT p.category_description, SUM(f.extended_sales_dollar_amount) AS total_sales
    FROM fact_sales f <YOUR CODE HERE>
    """
    
    df = pd.read_sql(query, engine)
    engine.dispose()
    return list(df.itertuples(index=False, name=None))

def generate_product_category_chart(data: list) -> None:
    """
    Generates a bar chart for product category performance and saves it as an image.
    """
    if not data:
        print("No product category data available to plot.")
        return
    
    categories, total_sales = zip(*data)
    
    plt.figure(figsize=(8, 6))
    plt.bar(categories, total_sales, color='mediumpurple')
    plt.xlabel('Product Category')
    plt.ylabel('Total Sales')
    plt.title('Sales Performance by Product Category')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    
    image_path = os.path.join(ROOT_PATH, 'n_report_product_category_performance.png')
    plt.savefig(image_path)
    plt.close()
    print(f"Product category performance chart saved to: {image_path}")

def main():
    # Retrieve product category sales performance.
    data = get_product_category_performance()
    
    # Optionally, print a summary of the data.
    print("Product Category Sales Performance:")
    for category, sales in data:
        print(f"{category}: ${sales:,.2f}")
    
    # Generate and save the bar chart.
    generate_product_category_chart(data)

if __name__ == "__main__":
    main()