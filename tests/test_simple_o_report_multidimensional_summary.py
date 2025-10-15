import os
import sys
import unittest
import pandas as pd

# Add the reports directory to the Python path
reports_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../practice_work/c_OLAP_reporting/reports'))
sys.path.insert(0, reports_path)

# Import the function to be tested
from o_report_multidimensional_summary import get_multidimensional_summary

class TestFirstMultidimensionalSummary(unittest.TestCase):
    def test_first_multidimensional_summary(self):
        """
        Test only the first non-aggregated multidimensional summary record
        to quickly check the overall validity of the solution.
        """
        expected_store, expected_product, expected_promotion, expected_sales = ("180", "448", "494", 210.27)
        
        # Retrieve the actual multidimensional summary data
        df = get_multidimensional_summary(limit_products=10, max_records=100)  # Retrieve more records to filter out total rows
        
        # Ensure at least one result exists
        self.assertGreaterEqual(len(df), 1, "The function should return at least one multidimensional summary record.")
        
        # Filter out total rows, assuming TOTAL rows contain "TOTAL" in any of the first three columns
        df_filtered = df[~df.iloc[:, :3].apply(lambda row: any("TOTAL" in str(val) for val in row), axis=1)]
        
        # Ensure there's at least one non-aggregated record
        self.assertGreaterEqual(len(df_filtered), 1, "No valid non-aggregated multidimensional summary records found.")
        
        # Extract the first valid row's data
        actual_store, actual_product, actual_promotion, actual_sales = tuple(df_filtered.iloc[0])
        
        # Check that the store ID matches
        self.assertEqual(actual_store, expected_store,
                         f"Expected store '{expected_store}' but got '{actual_store}'.")
        
        # Check that the product ID matches
        self.assertEqual(actual_product, expected_product,
                         f"Expected product '{expected_product}' but got '{actual_product}'.")
        
        # Check that the promotion ID matches
        self.assertEqual(actual_promotion, expected_promotion,
                         f"Expected promotion '{expected_promotion}' but got '{actual_promotion}'.")
        
        # Check that the sales value matches within a reasonable tolerance
        self.assertAlmostEqual(actual_sales, expected_sales, places=2,
                               msg=f"Expected total sales '{expected_sales}' but got '{actual_sales}'.")

if __name__ == '__main__':
    unittest.main()
