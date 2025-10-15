import os
import sys
import unittest
import math

# Add the reports directory to the Python path
reports_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../practice_work/c_OLAP_reporting/reports'))
sys.path.insert(0, reports_path)

# Import the function to be tested
from i_report_inventory_turnover import get_inventory_turnover_data

class TestFirstInventoryTurnover(unittest.TestCase):
    def test_first_inventory_turnover(self):
        """
        Test only the first record from the inventory turnover data
        to quickly check the overall validity of the solution.
        """
        expected_product_id, expected_quantity, expected_trans_count, expected_inv_amount = (6114, 125, 2, 1167.07)
        
        # Retrieve the actual inventory turnover data
        actual_values = get_inventory_turnover_data()
        
        # Ensure that at least one record exists
        self.assertGreaterEqual(len(actual_values), 1, "The function should return at least one inventory turnover record.")
        
        # Extract the first inventory turnover record
        actual_product_id, actual_quantity, actual_trans_count, actual_inv_amount = actual_values[0]
        
        # Check that the product ID matches
        self.assertEqual(actual_product_id, expected_product_id,
                         f"Expected product ID {expected_product_id} but got {actual_product_id}.")
        
        # Check that the total quantity matches
        self.assertEqual(actual_quantity, expected_quantity,
                         f"Expected total quantity {expected_quantity} but got {actual_quantity}.")
        
        # Check that the transaction count matches
        self.assertEqual(actual_trans_count, expected_trans_count,
                         f"Expected transaction count {expected_trans_count} but got {actual_trans_count}.")
        
        # Check that the total inventory amount matches within a reasonable tolerance
        self.assertTrue(math.isclose(actual_inv_amount, expected_inv_amount, rel_tol=1e-2),
                        f"Expected total inventory amount {expected_inv_amount} but got {actual_inv_amount}.")

if __name__ == '__main__':
    unittest.main()
