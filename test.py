
import unittest
from unittest.mock import patch
from main import equipment, loans, show_equipment, show_loans
from main import borrow_equipment, return_equipment


class TestLabEquipment(unittest.TestCase):

    def setUp(self):
        # Reset equipment before each test
        for item in equipment.values():
            item.quantity = item.original_quantity

        loans.clear()

    def test_equipment_exists(self):
        self.assertIn("Laptop", equipment)
        self.assertIn("Arduino Kit", equipment)
        self.assertIn("Keyboard", equipment)
        self.assertIn("Mouse", equipment)
        self.assertIn("Monitor", equipment)
        self.assertIn("Headphones", equipment)

    def test_equipment_quantity(self):
        self.assertEqual(equipment["Laptop"].quantity, 10)
        self.assertEqual(equipment["Mouse"].quantity, 15)

    def test_borrow_equipment(self):
        with patch("builtins.input", side_effect=["John", "Keyboard"]):
            borrow_equipment()

        self.assertEqual(equipment["Keyboard"].quantity, 7)
        self.assertEqual(len(loans), 1)
        self.assertEqual(loans[0]["student"], "John")

    def test_borrow_unavailable_equipment(self):
        equipment["Keyboard"].quantity = 0

        with patch("builtins.input", side_effect=["John", "Keyboard"]):
            borrow_equipment()

        self.assertEqual(equipment["Keyboard"].quantity, 0)
        self.assertEqual(len(loans), 0)

    def test_invalid_equipment(self):
        with patch("builtins.input", side_effect=["John", "Table"]):
            borrow_equipment()

        self.assertEqual(len(loans), 0)

    def test_empty_name(self):
        with patch("builtins.input", side_effect=["", "Laptop"]):
            borrow_equipment()

        self.assertEqual(len(loans), 0)

    def test_return_equipment(self):
        equipment["Mouse"].borrow()
        loans.append({"student": "John", "item": "Mouse"})

        with patch("builtins.input", side_effect=["John", "Mouse"]):
            return_equipment()

        self.assertEqual(equipment["Mouse"].quantity, 15)
        self.assertEqual(len(loans), 0)

    def test_wrong_student_return(self):
        equipment["Mouse"].borrow()
        loans.append({"student": "John", "item": "Mouse"})

        with patch("builtins.input", side_effect=["Peter", "Mouse"]):
            return_equipment()

        self.assertEqual(equipment["Mouse"].quantity, 14)
        self.assertEqual(len(loans), 1)


if __name__ == "__main__":
    unittest.main()
