"""
Module: store_district_trends_report_template
Description:
    This is a template for retrieving and visualizing sales trends by store district.
    Your task is to complete the SQL query where indicated.

    The function `get_store_district_trends()` should connect to the database,
    aggregate total sales by store district, and return the results as a list of tuples.
    Ensure that the final output structure remains unchanged.

    The function `generate_store_district_chart()` is already implemented
    and should not be modified. When executed as a script, the module should fetch the data,
    print it, and generate the corresponding bar chart.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
# Import database connection utility (ensure these are correctly implemented)
from connection_util import get_engine, ROOT_PATH

def get_store_district_trends() -> list:
    """
    Retrieves sales trends by store district.
    
    Executes a SQL query to aggregate total sales by store district, orders the results in descending order,
    and returns the results as a list of tuples.
    
    Returns:
        list: A list of tuples where each tuple contains:
              - store_district (str): The store district.
              - total_sales (float): The aggregated total sales for that district.
    """
    engine = get_engine()
    
    # Complete the SQL query below where indicated
    query = """
    SELECT s.store_district, <YOUR CODE HERE> AS total_sales
    FROM fact_sales f <YOUR CODE HERE>
    """
    
    df = pd.read_sql(query, engine)
    engine.dispose()
    return list(df.itertuples(index=False, name=None))

def generate_store_district_chart(data: list) -> None:
    """
    Generates a bar chart for sales trends by store district and saves it as an image.
    """
    if not data:
        print("No store district data available to plot.")
        return
    
    districts, total_sales = zip(*data)
    
    plt.figure(figsize=(10, 6))
    plt.bar(districts, total_sales, color='coral')
    plt.xlabel('Store District')
    plt.ylabel('Total Sales')
    plt.title('Sales Trends by Store District')
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    image_path = os.path.join(ROOT_PATH, 'j_report_store_district_trends.png')
    plt.savefig(image_path)
    plt.close()
    print(f"Store district trends chart saved to: {image_path}")

def main():
    # Retrieve the store district trends data.
    data = get_store_district_trends()
    
    # Optionally, print a summary of the data.
    print("Store District Trends:")
    for district, sales in data:
        print(f"{district}: ${sales:,.2f}")
    
    # Generate and save the bar chart.
    generate_store_district_chart(data)

if __name__ == "__main__":
    main()
