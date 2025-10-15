import os
import sys
import unittest
import math

# Add the reports directory to the Python path
reports_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../practice_work/c_OLAP_reporting/reports'))
sys.path.insert(0, reports_path)

# Import the function to be tested
from h_report_regional_sales_distribution import get_regional_sales

class TestFirstRegionalSales(unittest.TestCase):
    def test_first_regional_sales(self):
        """
        Test only the first region's sales data
        to quickly check the overall validity of the solution.
        """
        expected_region, expected_sales = ("Canada", 10336205.64)
        
        # Retrieve the actual regional sales data
        actual_values = get_regional_sales()
        
        # Ensure that at least one record exists
        self.assertGreaterEqual(len(actual_values), 1, "The function should return at least one regional sales record.")
        
        # Extract the first region's data
        actual_region, actual_sales = actual_values[0]
        
        # Check that the region name matches
        self.assertEqual(actual_region, expected_region,
                         f"Expected region '{expected_region}' but got '{actual_region}'.")
        
        # Check that the total sales match within a reasonable tolerance
        self.assertTrue(math.isclose(actual_sales, expected_sales, rel_tol=1e-2),
                        f"Expected total sales for '{expected_region}' to be {expected_sales} but got {actual_sales}.")

if __name__ == '__main__':
    unittest.main()
