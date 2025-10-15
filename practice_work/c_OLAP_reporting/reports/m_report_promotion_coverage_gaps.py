"""
Module: promotion_coverage_gaps_report_template_m
Description:
    This is a template for retrieving and visualizing promotions with low sales coverage.
    Your task is to complete the SQL query where indicated.

    The function `get_promotion_coverage_gaps()` should connect to the database,
    retrieve sales count per promotion, and return the results as a list of tuples.
    Ensure that the final output structure remains unchanged.

    The function `generate_promotion_coverage_chart()` is already implemented
    and should not be modified. When executed as a script, the module should fetch the data,
    print it, and generate the corresponding bar chart.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
# Import database connection utility (ensure these are correctly implemented)
from connection_util import get_engine, ROOT_PATH

def get_promotion_coverage_gaps(limit: int = 20) -> list:
    """
    Retrieves the promotions with the lowest sales coverage.
    
    Executes a SQL query to count sales linked to each promotion, orders the results in ascending order,
    and returns the results as a list of tuples.
    
    Parameters:
        limit (int): The number of promotions to retrieve (default: 20).
    
    Returns:
        list: A list of tuples where each tuple contains:
              - promotion_name (str): The name of the promotion.
              - sales_count (int): The total number of sales associated with that promotion.
    """
    engine = get_engine()
    
    # Complete the SQL query below where indicated
    query = f"""
    SELECT p.promotion_name, <YOUR CODE HERE> AS sales_count
    FROM dim_promotion p <YOUR CODE HERE>
    """
    
    df = pd.read_sql(query, engine)
    engine.dispose()
    return list(df.itertuples(index=False, name=None))

def generate_promotion_coverage_chart(data: list) -> None:
    """
    Generates a bar chart for promotions with low sales coverage and saves it as an image.
    """
    if not data:
        print("No promotion coverage gap data available to plot.")
        return
    
    promotions, sales_counts = zip(*data)
    
    plt.figure(figsize=(10, 6))
    plt.barh(promotions, sales_counts, color='goldenrod')
    plt.xlabel('Number of Sales')
    plt.title('Promotions with Low Sales Coverage')
    plt.gca().invert_yaxis()
    plt.tight_layout()
    
    image_path = os.path.join(ROOT_PATH, 'm_report_promotion_coverage_gaps.png')
    plt.savefig(image_path)
    plt.close()
    print(f"Promotion coverage gaps chart saved to: {image_path}")

def main():
    # Retrieve the promotions with the lowest sales coverage.
    data = get_promotion_coverage_gaps()
    
    # Optionally, print a summary of the data.
    print("Promotions with Low Sales Coverage:")
    for promotion, sales in data:
        print(f"{promotion}: {sales} sales")
    
    # Generate and save the bar chart.
    generate_promotion_coverage_chart(data)

if __name__ == "__main__":
    main()
