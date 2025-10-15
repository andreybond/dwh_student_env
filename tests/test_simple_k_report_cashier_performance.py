import os
import sys
import unittest
import math

# Add the reports directory to the Python path
reports_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../practice_work/c_OLAP_reporting/reports'))
sys.path.insert(0, reports_path)

# Import the function to be tested
from k_report_cashier_performance import get_cashier_performance

class TestFirstCashierPerformance(unittest.TestCase):
    def test_first_cashier_performance(self):
        """
        Test only the first cashier's performance
        to quickly check the overall validity of the solution.
        """
        expected_cashier, expected_sales = ("Timothy Smith", 101851.62)
        
        # Retrieve the actual cashier performance data
        actual_values = get_cashier_performance()
        
        # Ensure that at least one record exists
        self.assertGreaterEqual(len(actual_values), 1, "The function should return at least one cashier performance record.")
        
        # Extract the first cashier's data
        actual_cashier, actual_sales = actual_values[0]
        
        # Check that the cashier name matches
        self.assertEqual(actual_cashier, expected_cashier,
                         f"Expected cashier '{expected_cashier}' but got '{actual_cashier}'.")
        
        # Check that the total sales match within a reasonable tolerance
        self.assertTrue(math.isclose(actual_sales, expected_sales, rel_tol=1e-2),
                        f"Expected total sales for '{expected_cashier}' to be {expected_sales} but got {actual_sales}.")

if __name__ == '__main__':
    unittest.main()
