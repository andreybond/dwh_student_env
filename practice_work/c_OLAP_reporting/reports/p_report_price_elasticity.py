"""
Module: price_elasticity_report_template
Description:
    This is a template for analyzing price elasticity by exploring the relationship between discount ratios, 
    sales quantities, and gross profit. Your task is to complete the SQL query where indicated.

    The function `get_price_elasticity_data()` should:
    - Retrieve **discount ratio** (discounted price / regular price), **sales quantity**, and **gross profit**.
    - Ensure that `regular_unit_price > 0` to prevent division errors.

    The function `generate_price_elasticity_chart()` is already implemented
    and should not be modified. When executed as a script, the module should fetch the data,
    print it, and generate the corresponding scatter plot.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
# Import database connection utility (ensure these are correctly implemented)
from connection_util import get_engine, ROOT_PATH

def get_price_elasticity_data() -> pd.DataFrame:
    """
    Retrieves data related to price elasticity, focusing on:
    - The **discount ratio** (discounted price / regular price).
    - The **sales quantity** for different discount levels.
    - The **gross profit** at different discount ratios.

    Returns:
        pd.DataFrame: DataFrame containing discount ratios, sales quantities, and gross profits.
    """
    engine = get_engine()
    
    # Complete the SQL query below where indicated
    query = """
    SELECT 
        <YOUR CODE HERE> AS discount_ratio,
        sales_quantity,
        extended_gross_profit_dollar_amount
    FROM fact_sales <YOUR CODE HERE>
    """
    
    df = pd.read_sql(query, engine)
    engine.dispose()
    return df

def generate_price_elasticity_chart(df: pd.DataFrame) -> None:
    """
    Generates and saves a scatter plot to analyze price elasticity.
    """
    if df.empty:
        print("No data available to generate the chart.")
        return
    
    plt.figure(figsize=(8,6))
    scatter = plt.scatter(df['discount_ratio'], df['extended_gross_profit_dollar_amount'], 
                          alpha=0.3, c=df['sales_quantity'], cmap='viridis')
    plt.colorbar(scatter, label='Sales Quantity')
    plt.xlabel('Discount Ratio (Discounted / Regular Price)')
    plt.ylabel('Gross Profit')
    plt.title('Price Elasticity and Profitability Analysis')
    plt.tight_layout()
    
    image_path = os.path.join(ROOT_PATH, 'p_report_price_elasticity.png')
    plt.savefig(image_path)
    plt.close()
    print(f"✅ Price Elasticity chart saved to: {image_path}")

def main():
    """
    Main function to:
    - Retrieve sales data for price elasticity analysis.
    - Print a sample of the dataset.
    - Generate and save the scatter plot.
    """
    df = get_price_elasticity_data()
    print("📊 Sample Price Elasticity Data (First 10 Rows):")
    print(df.head(10))
    generate_price_elasticity_chart(df)

if __name__ == "__main__":
    main()