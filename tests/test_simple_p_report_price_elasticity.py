import os
import sys
import unittest
import pandas as pd

# Add the reports directory to the Python path
reports_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../practice_work/c_OLAP_reporting/reports'))
sys.path.insert(0, reports_path)

# Import the function to be tested
from p_report_price_elasticity import get_price_elasticity_data

class TestFirstPriceElasticity(unittest.TestCase):
    def test_first_price_elasticity(self):
        """
        Test only the first price elasticity record
        to quickly check the overall validity of the solution.
        """
        expected_ratio, expected_quantity, expected_profit = (0.734874, 9, 352.13)
        
        # Retrieve the actual price elasticity data
        df = get_price_elasticity_data()
        
        # Ensure that at least one record exists
        self.assertGreaterEqual(len(df), 1, "The function should return at least one price elasticity record.")
        
        # Extract the first row's data
        actual_ratio, actual_quantity, actual_profit = tuple(df.iloc[0])
        
        # Check that the discount ratio matches within high precision
        self.assertAlmostEqual(actual_ratio, expected_ratio, places=6,
                               msg=f"Expected discount ratio {expected_ratio}, but got {actual_ratio}.")
        
        # Check that the sales quantity matches
        self.assertEqual(actual_quantity, expected_quantity,
                         f"Expected sales quantity {expected_quantity}, but got {actual_quantity}.")
        
        # Check that the gross profit matches within a reasonable tolerance
        self.assertAlmostEqual(actual_profit, expected_profit, places=2,
                               msg=f"Expected gross profit {expected_profit}, but got {actual_profit}.")

if __name__ == '__main__':
    unittest.main()
