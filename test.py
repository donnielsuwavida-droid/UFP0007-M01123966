
import unittest
import main
from unittest.mock import patch
from io import StringIO
from contextlib import redirect_stdout


class TestLabEquipment(unittest.TestCase):

    def setUp(self):
        # Reset equipment before each test
        for item in main.equipment.values():
            item.available = item.quantity

        main.loans.clear()

    # Test 1: Borrow equipment successfully
    def test_borrow_laptop(self):
        with patch("builtins.input",
                   side_effect=["John", "Laptop"]):
            main.borrow_equipment()

        self.assertEqual(
            main.equipment["Laptop"].available, 9
        )
        self.assertEqual(len(main.loans), 1)

    # Test 2: Check invalid equipment
    def test_invalid_equipment(self):
        output = StringIO()

        with patch("builtins.input",
                   side_effect=["John", "Phone"]):
            with redirect_stdout(output):
                main.borrow_equipment()

        self.assertIn("Equipment not found", output.getvalue())

    # Test 3: Check empty name
    def test_empty_name(self):
        output = StringIO()

        with patch("builtins.input",
                   side_effect=["", "Laptop"]):
            with redirect_stdout(output):
                main.borrow_equipment()

        self.assertIn(
            "cannot be empty", output.getvalue()
        )

    # Test 4: Check out of stock
    def test_out_of_stock(self):
        main.equipment["Laptop"].available = 0
        output = StringIO()

        with patch("builtins.input",
                   side_effect=["John", "Laptop"]):
            with redirect_stdout(output):
                main.borrow_equipment()

        self.assertIn(
            "out of stock", output.getvalue()
        )

    # Test 5: Check borrowed equipment
    def test_show_loans(self):
        main.loans.append({
            "student": "John",
            "item": "Laptop"
        })

        output = StringIO()

        with redirect_stdout(output):
            main.show_loans()

        self.assertIn("John", output.getvalue())
        self.assertIn("Laptop", output.getvalue())


if __name__ == "__main__":
    unittest.main()
