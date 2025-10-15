import os
import sys
import unittest

# Add the reports directory to the Python path
reports_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../practice_work/c_OLAP_reporting/reports'))
sys.path.insert(0, reports_path)

# Import the function to be tested
from n_report_product_category_performance import get_product_category_performance

class TestFirstProductCategoryPerformance(unittest.TestCase):
    def test_first_product_category_performance(self):
        """
        Test only the first product category performance
        to quickly check the overall validity of the solution.
        """
        expected_category, expected_sales = ("Beverages", 17930438.59)
        
        # Retrieve the actual product category performance data
        actual_values = get_product_category_performance()
        
        # Ensure that at least one record exists
        self.assertGreaterEqual(len(actual_values), 1, "The function should return at least one product category performance record.")
        
        # Extract the first category's data
        actual_category, actual_sales = actual_values[0]
        
        # Check that the category name matches
        self.assertEqual(actual_category, expected_category,
                         f"Expected category '{expected_category}' but got '{actual_category}'.")
        
        # Check that the total sales match within a reasonable tolerance
        self.assertAlmostEqual(actual_sales, expected_sales, places=2,
                               msg=f"Expected total sales for '{expected_category}' to be {expected_sales} but got {actual_sales}.")

if __name__ == '__main__':
    unittest.main()
