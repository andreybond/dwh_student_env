import os
import sys
import unittest
import math

# Add the reports directory to the Python path
reports_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../practice_work/c_OLAP_reporting/reports'))
sys.path.insert(0, reports_path)

# Import the function to be tested
from g_report_sales_by_payment_method import get_sales_by_payment_method

class TestFirstSalesByPaymentMethod(unittest.TestCase):
    def test_first_sales_by_payment_method(self):
        """
        Test only the first payment method's sales data
        to quickly check the overall validity of the solution.
        """
        expected_method, expected_total = ("Cash", 9972862.28)
        
        # Retrieve the actual sales by payment method data
        actual_values = get_sales_by_payment_method()
        
        # Ensure that at least one record exists
        self.assertGreaterEqual(len(actual_values), 1, "The function should return at least one payment method's sales data.")
        
        # Extract the first payment method's data
        actual_method, actual_total = actual_values[0]
        
        # Check that the payment method matches
        self.assertEqual(actual_method, expected_method,
                         f"Expected payment method '{expected_method}' but got '{actual_method}'.")
        
        # Check that the total sales match within a reasonable tolerance
        self.assertTrue(math.isclose(actual_total, expected_total, rel_tol=1e-2),
                        f"Expected total sales for '{expected_method}' to be {expected_total} but got {actual_total}.")

if __name__ == '__main__':
    unittest.main()
