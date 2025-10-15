"""
Module: cashier_performance_report_template
Description:
    This is a template for retrieving and visualizing cashier performance based on total sales.
    Your task is to complete the SQL query where indicated.

    The function `get_cashier_performance()` should connect to the database,
    aggregate total sales per cashier, and return the results as a list of tuples.
    Ensure that the final output structure remains unchanged.

    The function `generate_cashier_performance_chart()` is already implemented
    and should not be modified. When executed as a script, the module should fetch the data,
    print it, and generate the corresponding bar chart.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
# Import database connection utility (ensure these are correctly implemented)
from connection_util import get_engine, ROOT_PATH

def get_cashier_performance() -> list:
    """
    Retrieves cashier sales performance data.
    
    Executes a SQL query to aggregate total sales by cashier, orders the results in descending order,
    and returns the results as a list of tuples.
    
    Returns:
        list: A list of tuples where each tuple contains:
              - cashier_name (str): The name of the cashier.
              - total_sales (float): The aggregated total sales for that cashier.
    """
    engine = get_engine()
    
    # Complete the SQL query below where indicated
    query = """
    SELECT c.cashier_name, <YOUR CODE HERE> AS total_sales
    FROM fact_sales f <YOUR CODE HERE>
    """
    
    df = pd.read_sql(query, engine)
    engine.dispose()
    return list(df.itertuples(index=False, name=None))

def generate_cashier_performance_chart(data: list) -> None:
    """
    Generates a bar chart for cashier sales performance and saves it as an image.
    """
    if not data:
        print("No cashier performance data available to plot.")
        return
    
    cashiers, total_sales = zip(*data)
    
    plt.figure(figsize=(10, 6))
    plt.barh(cashiers, total_sales, color='slateblue')
    plt.xlabel('Total Sales')
    plt.title('Top 20 Cashier Sales Performance')
    plt.gca().invert_yaxis()
    plt.tight_layout()
    
    image_path = os.path.join(ROOT_PATH, 'k_report_cashier_performance.png')
    plt.savefig(image_path)
    plt.close()
    print(f"Cashier performance chart saved to: {image_path}")

def main():
    # Retrieve the cashier performance data.
    data = get_cashier_performance()
    
    # Optionally, print a summary of the data.
    print("Top 20 Cashier Performance:")
    for cashier, sales in data:
        print(f"{cashier}: ${sales:,.2f}")
    
    # Generate and save the bar chart.
    generate_cashier_performance_chart(data)

if __name__ == "__main__":
    main()