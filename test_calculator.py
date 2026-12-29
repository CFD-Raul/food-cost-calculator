"""Basic tests for the calculator's core functions."""

import unittest

from calculator import (
    calculate_ingredient_cost,
    calculate_recipe_cost,
    calculate_cost_per_portion,
)


class CalculatorTests(unittest.TestCase):
    def test_ingredient_cost(self):
        self.assertAlmostEqual(calculate_ingredient_cost(2, 12), 24)

    def test_fractional_quantity(self):
        self.assertAlmostEqual(calculate_ingredient_cost(0.25, 8), 2)

    def test_free_ingredient(self):
        self.assertEqual(calculate_ingredient_cost(2, 0), 0)

    def test_recipe_total(self):
        ingredients = [
            {"quantity": 2, "unit_price": 12},
            {"quantity": 2, "unit_price": 3},
            {"quantity": 1, "unit_price": 12},
        ]
        self.assertAlmostEqual(calculate_recipe_cost(ingredients), 42)

    def test_cost_per_portion(self):
        self.assertAlmostEqual(calculate_cost_per_portion(42, 10), 4.20)

    def test_invalid_quantity(self):
        with self.assertRaises(ValueError):
            calculate_ingredient_cost(0, 12)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_ingredient_cost(2, -1)

    def test_non_finite_number(self):
        with self.assertRaises(ValueError):
            calculate_ingredient_cost(float("nan"), 12)

    def test_zero_portions(self):
        with self.assertRaises(ValueError):
            calculate_cost_per_portion(42, 0)

    def test_fractional_portions(self):
        with self.assertRaises(ValueError):
            calculate_cost_per_portion(42, 2.5)


if __name__ == "__main__":
    unittest.main()
