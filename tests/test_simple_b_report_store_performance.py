import os
import sys
import unittest
import math

# Add the reports directory to the Python path
reports_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../practice_work/c_OLAP_reporting/reports'))
sys.path.insert(0, reports_path)

# Import the function to be tested
from b_report_store_performance import get_top_20_store_performance

class TestFirstTopStorePerformance(unittest.TestCase):
    def test_first_top_store_performance(self):
        """
        Test only the first store from the top 20 performance data 
        to quickly check the overall validity of the solution.
        """
        expected_store, expected_sales = ("Christopherside Store", 188608.58)
        
        # Retrieve the actual top store performance data
        actual_values = get_top_20_store_performance()
        
        # Ensure at least one value exists
        self.assertGreaterEqual(len(actual_values), 1, "The function should return at least one store's performance data.")
        
        # Extract the first store's data
        actual_store, actual_sales = actual_values[0]
        
        # Check that the first store matches
        self.assertEqual(actual_store, expected_store,
                         f"Expected store '{expected_store}' but got '{actual_store}'.")
        
        # Check that the first store's sales match within a reasonable tolerance
        self.assertTrue(math.isclose(actual_sales, expected_sales, rel_tol=1e-2),
                        f"Expected sales for '{expected_store}' to be {expected_sales} but got {actual_sales}.")

if __name__ == '__main__':
    unittest.main()
