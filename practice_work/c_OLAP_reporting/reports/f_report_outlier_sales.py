"""
Module: outlier_sales_report_template
Description:
    This is a template for retrieving and visualizing outlier sales transactions.
    Your task is to complete the SQL queries where indicated.

    The function `get_outlier_sales()` should connect to the database,
    calculate the average gross profit, determine a threshold (three times the average),
    and return a DataFrame of transactions exceeding that threshold.
    Ensure that the final output structure remains unchanged.

    The function `generate_outlier_sales_chart()` is already implemented
    and should not be modified. When executed as a script, the module should fetch the data,
    print it, save it as CSV, and generate the corresponding chart.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
# Import database connection utility (ensure these are correctly implemented)
from connection_util import get_engine, ROOT_PATH

def get_outlier_sales() -> pd.DataFrame:
    """
    Retrieves outlier sales transactions where the gross profit is greater than three times the average.
    
    Returns:
        pd.DataFrame: A DataFrame with columns:
                      - sale_id
                      - extended_gross_profit_dollar_amount
    """
    engine = get_engine()
    
    # Complete the SQL query below where indicated
    avg_query = """
    SELECT <YOUR CODE HERE> AS avg_profit FROM fact_sales;
    """
    avg_profit = pd.read_sql(avg_query, engine)['avg_profit'][0]
    threshold = avg_profit * 3
    
    # Complete the SQL query below where indicated
    query = f"""
    SELECT sale_id, extended_gross_profit_dollar_amount
    FROM fact_sales <YOUR CODE HERE>
    """
    
    df = pd.read_sql(query, engine)
    engine.dispose()
    return df

def generate_outlier_sales_chart(df: pd.DataFrame) -> None:
    """
    Generates a horizontal bar chart for the outlier sales transactions and saves it to a file.
    """
    if df.empty:
        print("No outlier sales data to plot.")
        return
    
    sale_ids = df['sale_id'].astype(str)
    gross_profits = df['extended_gross_profit_dollar_amount']
    
    plt.figure(figsize=(10, 6))
    plt.barh(sale_ids, gross_profits, color='red')
    plt.xlabel('Extended Gross Profit ($)')
    plt.title('Outlier Sales Transactions')
    plt.tight_layout()
    
    image_path = os.path.join(ROOT_PATH, 'f_report_outlier_sales.png')
    plt.savefig(image_path)
    plt.close()
    print(f"Outlier sales chart saved to: {image_path}")

def main():
    # Retrieve outlier sales data once.
    df = get_outlier_sales()
    
    # Save the outlier transactions as CSV.
    output_csv = os.path.join(ROOT_PATH, 'f_report_outlier_sales.csv')
    df.to_csv(output_csv, index=False)
    print("Outlier Sales Transactions saved to:", output_csv)
    
    # Print a summary of the outlier transactions.
    print("\nOutlier Sales Transactions:")
    for _, row in df.iterrows():
        print(f"Sale ID: {row['sale_id']}, Extended Gross Profit: ${row['extended_gross_profit_dollar_amount']:,.2f}")
    
    # Generate and save the chart.
    generate_outlier_sales_chart(df)

if __name__ == "__main__":
    main()
