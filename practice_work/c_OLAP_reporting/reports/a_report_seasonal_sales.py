"""
Module: seasonal_sales_report_template
Description:
    This is a template for retrieving and visualizing seasonal sales trends.
    Your task is to complete the SQL query where indicated.

    The get_seasonal_sales() function should connect to the database, 
    aggregate sales by month, and return the data as a list of tuples (month, total_sales).
    Ensure that the final output structure remains unchanged.

    The generate_sales_image() function is already implemented and should not be modified.
    When executed as a script, the module should fetch the data, print it, and generate the chart.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
# Import database connection utility (ensure these are correctly implemented)
from connection_util import get_engine, ROOT_PATH

def get_seasonal_sales() -> list:
    """
    Retrieves seasonal sales data by aggregating the total sales dollar amount for each month.

    Returns:
        list: A list of tuples, where each tuple contains:
              - month (int): The month number (1 to 12).
              - total_sales (float): The total sales amount for that month.
    """
    # Establish connection to the database
    engine = get_engine()
    
    # Complete the SQL query below where indicated
    query = """
    SELECT d.month, SUM(f.extended_sales_dollar_amount) AS total_sales
    FROM fact_sales f <YOUR CODE HERE>
    """
    
    # Execute the query and fetch the data into a DataFrame
    df = pd.read_sql(query, engine)
    
    # Close the database connection
    engine.dispose()
    
    # Convert the DataFrame into a list of tuples: (month, total_sales)
    seasonal_sales_list = list(df.itertuples(index=False, name=None))
    
    return seasonal_sales_list

def generate_sales_image(sales_data: list) -> None:
    """
    Generates a bar chart image of seasonal sales data and saves it to a file.
    
    Parameters:
        sales_data (list): A list of tuples where each tuple contains the month number and total sales.
    """
    months = [t[0] for t in sales_data]
    total_sales = [t[1] for t in sales_data]
    
    plt.figure(figsize=(8,6))
    plt.bar(months, total_sales, color='skyblue')
    plt.xlabel('Month')
    plt.ylabel('Total Sales')
    plt.title('Seasonal Sales Trends')
    plt.xticks(range(1, 13))
    plt.tight_layout()
    
    image_path = os.path.join(ROOT_PATH, 'a_report_seasonal_sales.png')
    plt.savefig(image_path)
    print(f"Image saved to: {image_path}")

if __name__ == "__main__":
    # Retrieve sales data
    sales_data = get_seasonal_sales()
    
    # Print sales data to the console
    print("Seasonal Sales Data (Month, Total Sales):")
    for month, total_sales in sales_data:
        print(f"Month {month}: ${total_sales:,.2f}")
    
    # Generate and save the sales image
    generate_sales_image(sales_data)