"""
Module: regional_sales_distribution_report_template
Description:
    This is a template for retrieving and visualizing regional sales distribution.
    Your task is to complete the SQL query where indicated.

    The function `get_regional_sales()` should connect to the database,
    aggregate total sales by store region, and return the top 10 results (sorted descending by total sales).
    Ensure that the final output structure remains unchanged.

    The function `generate_regional_sales_chart()` is already implemented
    and should not be modified. When executed as a script, the module should fetch the data,
    print it, and generate the corresponding chart.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
# Import database connection utility (ensure these are correctly implemented)
from connection_util import get_engine, ROOT_PATH

def get_regional_sales() -> list:
    """
    Retrieves the top 10 regional sales results.
    
    Aggregates total sales by store region, orders the results in descending order,
    and limits the results to the top 10.
    
    Returns:
        list: A list of tuples where each tuple contains:
              - store_region (str): The region of the store.
              - total_sales (float): The aggregated total sales for that region.
    """
    engine = get_engine()
    
    # Complete the SQL query below where indicated
    query = """
    SELECT s.store_region, <YOUR CODE HERE> AS total_sales
    FROM fact_sales f <YOUR CODE HERE>
    """
    
    df = pd.read_sql(query, engine)
    engine.dispose()
    return list(df.itertuples(index=False, name=None))

def generate_regional_sales_chart(data: list) -> None:
    """
    Generates a bar chart for the regional sales distribution (top 10) and saves it to a file.
    """
    if not data:
        print("No regional sales data available to plot.")
        return
    
    regions, sales = zip(*data)
    
    plt.figure(figsize=(26, 6))
    plt.bar(regions, sales, color='teal')
    plt.xlabel('Store Region')
    plt.ylabel('Total Sales')
    plt.title('Regional Sales Distribution - TOP 10')
    plt.xticks(rotation=75)
    plt.tight_layout()
    
    image_path = os.path.join(ROOT_PATH, '08_report_regional_sales_distribution_top10.png')
    plt.savefig(image_path)
    plt.close()
    print(f"Regional sales chart saved to: {image_path}")

def main():
    # Retrieve regional sales data.
    data = get_regional_sales()
    
    # Optionally, print a summary of the data.
    print("Regional Sales Distribution (Top 10):")
    for region, total_sales in data:
        print(f"{region}: ${total_sales:,.2f}")
    
    # Generate and save the chart.
    generate_regional_sales_chart(data)

if __name__ == "__main__":
    main()