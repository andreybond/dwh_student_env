import os
import sys
import unittest
import math

# Add the reports directory to the Python path
reports_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../practice_work/c_OLAP_reporting/reports'))
sys.path.insert(0, reports_path)

# Import the function to be tested
from j_report_store_district_trends import get_store_district_trends

class TestFirstStoreDistrictTrend(unittest.TestCase):
    def test_first_store_district_trend(self):
        """
        Test only the first store district trend
        to quickly check the overall validity of the solution.
        """
        expected_district, expected_sales = ("Texas", 11402554.15)
        
        # Retrieve the actual store district trends data
        actual_values = get_store_district_trends()
        
        # Ensure that at least one record exists
        self.assertGreaterEqual(len(actual_values), 1, "The function should return at least one store district trend record.")
        
        # Extract the first district's data
        actual_district, actual_sales = actual_values[0]
        
        # Check that the district name matches
        self.assertEqual(actual_district, expected_district,
                         f"Expected district '{expected_district}' but got '{actual_district}'.")
        
        # Check that the total sales match within a reasonable tolerance
        self.assertTrue(math.isclose(actual_sales, expected_sales, rel_tol=1e-2),
                        f"Expected total sales for '{expected_district}' to be {expected_sales} but got {actual_sales}.")

if __name__ == '__main__':
    unittest.main()
