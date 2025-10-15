import os
import sys
import unittest
import math

# Add the reports directory to the Python path
reports_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../practice_work/c_OLAP_reporting/reports'))
sys.path.insert(0, reports_path)

# Import the function to be tested
from e_report_discount_impact import get_discount_impact_data

class TestFirstTopDiscountImpact(unittest.TestCase):
    def test_first_top_discount_impact(self):
        """
        Test only the first record from the top 5 discount impact data
        to quickly check the overall validity of the solution.
        """
        expected_discount, expected_qty, expected_profit = (0.68, 10.00, 6026.27)
        
        # Retrieve the actual discount impact data
        actual_values = get_discount_impact_data()
        
        # Ensure that there is at least one record
        self.assertGreaterEqual(len(actual_values), 1, "The function should return at least one discount impact record.")
        
        # Sort the data in descending order by avg_profit (third element) and pick the first one
        top_record = sorted(actual_values, key=lambda x: x[2], reverse=True)[0]
        actual_discount, actual_qty, actual_profit = top_record
        
        # Check that the discount ratio matches
        self.assertTrue(math.isclose(actual_discount, expected_discount, rel_tol=1e-2),
                        f"Expected discount ratio {expected_discount}, but got {actual_discount}.")
        
        # Check that the average quantity matches
        self.assertEqual(actual_qty, expected_qty,
                         f"Expected average quantity {expected_qty}, but got {actual_qty}.")
        
        # Check that the average profit matches within a reasonable tolerance
        self.assertTrue(math.isclose(actual_profit, expected_profit, rel_tol=1e-2),
                        f"Expected average profit {expected_profit}, but got {actual_profit}.")

if __name__ == '__main__':
    unittest.main()
