import os
import sys
import unittest
import math
import pandas as pd

# Add the reports directory to the Python path
reports_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../practice_work/c_OLAP_reporting/reports'))
sys.path.insert(0, reports_path)

# Import the function to be tested
from f_report_outlier_sales import get_outlier_sales

class TestFirstOutlierSale(unittest.TestCase):
    def test_first_outlier_sale(self):
        """
        Test only the first record from the top 5 outlier sales transactions
        to quickly check the overall validity of the solution.
        """
        expected_sale_id, expected_profit = (63966.0, 6026.27)
        
        # Retrieve the actual outlier sales data
        df = get_outlier_sales()
        
        # Ensure that there is at least one record
        self.assertGreaterEqual(len(df), 1, "The function should return at least one outlier sales record.")
        
        # Assume the DataFrame is sorted descending by extended_gross_profit_dollar_amount.
        first_record = df.iloc[0]
        actual_sale_id = first_record['sale_id']
        actual_profit = first_record['extended_gross_profit_dollar_amount']
        
        # Check that the sale ID matches
        self.assertEqual(actual_sale_id, expected_sale_id,
                         f"Expected sale ID {expected_sale_id}, but got {actual_sale_id}.")
        
        # Check that the gross profit matches within a reasonable tolerance
        self.assertTrue(math.isclose(actual_profit, expected_profit, rel_tol=1e-2),
                        f"Expected gross profit {expected_profit}, but got {actual_profit}.")

if __name__ == '__main__':
    unittest.main()
