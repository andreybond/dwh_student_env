"""
Module: discount_impact_report_template
Description:
    This is a template for retrieving and visualizing discount impact data.
    Your task is to complete the SQL query where indicated.

    The function `get_discount_impact_data()` should connect to the database,
    calculate the discount ratio, average sales quantity, and average gross profit,
    and return the results as a list of tuples.
    Ensure that the final output structure remains unchanged.

    The functions `generate_quantity_chart()` and `generate_profit_chart()` are already implemented
    and should not be modified. When executed as a script, the module should fetch the data, print it,
    and generate the corresponding charts.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
# Import database connection utility (ensure these are correctly implemented)
from connection_util import get_engine, ROOT_PATH

def get_discount_impact_data() -> list:
    """
    Retrieves discount impact data by calculating the discount ratio,
    average sales quantity, and average gross profit.
    
    Returns:
        list: A list of tuples, where each tuple contains:
              - discount_ratio (float): The ratio of discount price to regular price.
              - avg_quantity (float): The average sales quantity.
              - avg_profit (float): The average gross profit.
    """
    engine = get_engine()
    
    # Complete the SQL query below where indicated
    query = """
    SELECT 
        <YOUR CODE HERE> AS discount_ratio,
        <YOUR CODE HERE> AS avg_quantity,
        <YOUR CODE HERE> AS avg_profit
    FROM fact_sales <YOUR CODE HERE>
    """
    
    df = pd.read_sql(query, engine)
    engine.dispose()
    return list(df.itertuples(index=False, name=None))

def generate_quantity_chart(data: list) -> None:
    """
    Generates a chart for Discount Ratio vs. Average Sales Quantity and saves it to a file.
    """
    discount_ratios = [item[0] for item in data]
    avg_quantities = [item[1] for item in data]
    
    plt.figure(figsize=(8,6))
    plt.plot(discount_ratios, avg_quantities, 'g-', marker='o')
    plt.xlabel('Discount Ratio')
    plt.ylabel('Average Sales Quantity', color='green')
    plt.title('Discount Ratio vs. Average Sales Quantity')
    plt.tight_layout()
    image_path = os.path.join(ROOT_PATH, 'e_report_discount_impact_quantity.png')
    plt.savefig(image_path)
    plt.close()
    print(f"Quantity chart saved to: {image_path}")

def generate_profit_chart(data: list) -> None:
    """
    Generates a chart for Discount Ratio vs. Average Gross Profit and saves it to a file.
    """
    discount_ratios = [item[0] for item in data]
    avg_profits = [item[2] for item in data]
    
    plt.figure(figsize=(8,6))
    plt.plot(discount_ratios, avg_profits, 'b-', marker='o')
    plt.xlabel('Discount Ratio')
    plt.ylabel('Average Gross Profit', color='blue')
    plt.title('Discount Ratio vs. Average Gross Profit')
    plt.tight_layout()
    image_path = os.path.join(ROOT_PATH, 'e_report_discount_impact_profit.png')
    plt.savefig(image_path)
    plt.close()
    print(f"Profit chart saved to: {image_path}")

def main():
    # Retrieve discount impact data.
    data = get_discount_impact_data()
    
    # Optionally, print the data to the console.
    for discount_ratio, avg_quantity, avg_profit in data:
        print(f"Discount Ratio: {discount_ratio:.2f}, Avg Quantity: {avg_quantity:.2f}, Avg Profit: {avg_profit:.2f}")
    
    # Calculate the overall top 5 records based on avg_profit.
    top_5 = sorted(data, key=lambda x: x[2], reverse=True)[:5]
    print("\nOverall Top 5 Avg Profits:")
    for discount_ratio, avg_quantity, avg_profit in top_5:
        print(f"Discount Ratio: {discount_ratio:.2f}, Avg Quantity: {avg_quantity:.2f}, Avg Profit: {avg_profit:.2f}")
    
    # Generate and save the charts.
    generate_quantity_chart(data)
    generate_profit_chart(data)

if __name__ == "__main__":
    main()
