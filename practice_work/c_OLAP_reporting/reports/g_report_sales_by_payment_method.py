"""
Module: sales_by_payment_method_report_template
Description:
    This is a template for retrieving and visualizing sales distribution by payment method.
    Your task is to complete the SQL query where indicated.

    The function `get_sales_by_payment_method()` should connect to the database,
    aggregate total sales by payment method, and return the result as a list of tuples.
    Ensure that the final output structure remains unchanged.

    The function `generate_sales_chart()` is already implemented
    and should not be modified. When executed as a script, the module should fetch the data,
    print it, and generate the corresponding pie chart.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
# Import database connection utility (ensure these are correctly implemented)
from connection_util import get_engine, ROOT_PATH

def get_sales_by_payment_method() -> list:
    """
    Retrieves sales distribution by payment method from the database.
    
    Executes a SQL query to aggregate the total sales by payment method.
    
    Returns:
        list: A list of tuples where each tuple contains:
              - payment_method_description (str): The description of the payment method.
              - total_sales (float): The aggregated total sales for that payment method.
    """
    engine = get_engine()
    
    # Complete the SQL query below where indicated
    query = """
    SELECT pm.payment_method_description, <YOUR CODE HERE> AS total_sales
    FROM fact_sales f <YOUR CODE HERE>
    """
    
    df = pd.read_sql(query, engine)
    engine.dispose()
    return list(df.itertuples(index=False, name=None))

def generate_sales_chart(data: list) -> None:
    """
    Generates a pie chart for sales distribution by payment method and saves it to a file.
    """
    if not data:
        print("No data available to generate chart.")
        return
    
    payment_methods, total_sales = zip(*data)
    
    plt.figure(figsize=(8,6))
    plt.pie(total_sales, labels=payment_methods, autopct='%1.1f%%', startangle=140)
    plt.title('Sales Distribution by Payment Method')
    plt.tight_layout()
    
    image_path = os.path.join(ROOT_PATH, 'g_report_sales_by_payment_method.png')
    plt.savefig(image_path)
    plt.close()
    print(f"Sales by payment method chart saved to: {image_path}")

def main():
    # Retrieve the sales by payment method data.
    data = get_sales_by_payment_method()
    
    # Print a summary of the data.
    print("Sales by Payment Method:")
    for payment_method, total in data:
        print(f"{payment_method}: ${total:,.2f}")
    
    # Generate and save the pie chart.
    generate_sales_chart(data)

if __name__ == "__main__":
    main()