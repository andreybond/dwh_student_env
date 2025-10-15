import os
import sys
import unittest
import math

# Add the reports directory to the Python path
reports_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../practice_work/c_OLAP_reporting/reports'))
sys.path.insert(0, reports_path)

# Import the get_seasonal_sales function from the module
from a_report_seasonal_sales import get_seasonal_sales

class TestFirstMonthSeasonalSales(unittest.TestCase):
    def test_first_month_sales(self):
        """
        Test only the first value (January) from the seasonal sales data
        to quickly check the overall validity of the solution.
        """
        expected_month, expected_sales = (1, 3055410.50)
        
        # Retrieve the actual seasonal sales data
        actual_values = get_seasonal_sales()
        
        # Ensure at least one value exists
        self.assertGreaterEqual(len(actual_values), 1, "The function should return at least one month's sales data.")
        
        # Extract the first month's data
        actual_month, actual_sales = actual_values[0]
        
        # Check that the first month matches
        self.assertEqual(actual_month, expected_month,
                         f"Expected month {expected_month} but got {actual_month}.")
        
        # Check that the first month's sales match within a reasonable tolerance
        self.assertTrue(math.isclose(actual_sales, expected_sales, rel_tol=1e-2),
                        f"Expected sales for month {expected_month} to be {expected_sales} but got {actual_sales}.")

if __name__ == '__main__':
    unittest.main()
