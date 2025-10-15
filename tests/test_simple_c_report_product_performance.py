import os
import sys
import unittest
import math

# Add the reports directory to the Python path
reports_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../practice_work/c_OLAP_reporting/reports'))
sys.path.insert(0, reports_path)

# Import the function to be tested
from c_report_product_performance import get_top_20_product_performance

class TestFirstTopProductPerformance(unittest.TestCase):
    def test_first_top_product_performance(self):
        """
        Test only the first product from the top 20 best-selling products 
        to quickly check the overall validity of the solution.
        """
        expected_product, expected_sales = ("Allow business", 19875.65)
        
        # Retrieve the actual top product performance data
        actual_values = get_top_20_product_performance()
        
        # Ensure at least one value exists
        self.assertGreaterEqual(len(actual_values), 1, "The function should return at least one product's performance data.")
        
        # Extract the first product's data
        actual_product, actual_sales = actual_values[0]
        
        # Check that the first product matches
        self.assertEqual(actual_product, expected_product,
                         f"Expected product '{expected_product}' but got '{actual_product}'.")
        
        # Check that the first product's sales match within a reasonable tolerance
        self.assertTrue(math.isclose(actual_sales, expected_sales, rel_tol=1e-2),
                        f"Expected sales for '{expected_product}' to be {expected_sales} but got {actual_sales}.")

if __name__ == '__main__':
    unittest.main()
