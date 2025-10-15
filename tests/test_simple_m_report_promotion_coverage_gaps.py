import os
import sys
import unittest

# Add the reports directory to the Python path
reports_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../practice_work/c_OLAP_reporting/reports'))
sys.path.insert(0, reports_path)

# Import the function to be tested
from m_report_promotion_coverage_gaps import get_promotion_coverage_gaps

class TestFirstPromotionCoverageGap(unittest.TestCase):
    def test_first_promotion_coverage_gap(self):
        """
        Test only the first promotion coverage gap
        to quickly check the overall validity of the solution.
        """
        expected_promotion, expected_sales = ("Public-key mobile throughput Sale", 363)
        
        # Retrieve the actual promotion coverage gap data
        actual_values = get_promotion_coverage_gaps(limit=1)  # Retrieve only the first entry
        
        # Ensure at least one result exists
        self.assertGreaterEqual(len(actual_values), 1, "The function should return at least one promotion coverage gap record.")
        
        # Extract the first promotion's data
        actual_promotion, actual_sales = actual_values[0]
        
        # Check that the promotion name matches
        self.assertEqual(actual_promotion, expected_promotion,
                         f"Expected promotion '{expected_promotion}' but got '{actual_promotion}'.")
        
        # Check that the sales count matches
        self.assertEqual(actual_sales, expected_sales,
                         f"Expected sales count for '{expected_promotion}' to be {expected_sales} but got {actual_sales}.")

if __name__ == '__main__':
    unittest.main()
