"""
Report: Promotion Effectiveness Template
Description:
    This template is for retrieving and visualizing the effectiveness of promotions.
    Your task is to complete the SQL queries where indicated.

    The functions `top_20()` and `bottom_20()` should connect to the database,
    aggregate total sales per promotion, and generate charts.
    Ensure that the final output structure remains unchanged.

    Charting is already implemented and should not be modified.
    When executed as a script, the module should fetch the data, print it,
    and generate the corresponding charts.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
# Import database connection utility (ensure these are correctly implemented)
from connection_util import get_engine, ROOT_PATH

def top_20(engine):
    """
    Retrieves and visualizes the top 20 promotions by total sales.
    """
    # Complete the SQL query below where indicated
    query = """
    SELECT p.promotion_name, SUM(f.extended_sales_dollar_amount) AS total_sales
    FROM fact_sales f <YOUR CODE HERE>
    """
    
    df = pd.read_sql(query, engine)
    engine.dispose()
    plt.figure(figsize=(10,6))
    plt.barh(df['promotion_name'], df['total_sales'], color='purple')
    plt.xlabel('Total Sales')
    plt.title('Top 20 Promotions by Sales')
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig(os.path.join(ROOT_PATH, '04_report_promotion_effectiveness_top20.png'))

def bottom_20(engine):
    """
    Retrieves and visualizes the bottom 20 promotions by total sales.
    """
    # Complete the SQL query below where indicated
    query = """
    SELECT p.promotion_name, SUM(f.extended_sales_dollar_amount) AS total_sales
    FROM fact_sales f <YOUR CODE HERE>
    """
    
    df = pd.read_sql(query, engine)
    engine.dispose()
    plt.figure(figsize=(10,6))
    plt.barh(df['promotion_name'], df['total_sales'], color='purple')
    plt.xlabel('Total Sales')
    plt.title('Bottom 20 Promotions by Sales')
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig(os.path.join(ROOT_PATH, '04_report_promotion_effectiveness_bottom20.png'))

def main():
    engine = get_engine()
    top_20(engine)
    bottom_20(engine)
    
if __name__ == "__main__":
    main()
