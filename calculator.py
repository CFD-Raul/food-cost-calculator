"""Core calculations for the food cost calculator."""

import math


def calculate_ingredient_cost(quantity, unit_price):
    """Calculate a cost using matching quantity and price units."""
    if not math.isfinite(quantity) or quantity <= 0:
        raise ValueError("Quantity must be a positive finite number.")
    if not math.isfinite(unit_price) or unit_price < 0:
        raise ValueError("Unit price must be a non-negative finite number.")

    cost = quantity * unit_price
    if not math.isfinite(cost):
        raise ValueError("Ingredient cost is too large.")
    return cost


def calculate_recipe_cost(ingredients):
    """Add the costs of all ingredients in a recipe."""
    total = 0.0
    for ingredient in ingredients:
        total += calculate_ingredient_cost(
            ingredient["quantity"], ingredient["unit_price"]
        )
    if not math.isfinite(total):
        raise ValueError("Recipe cost is too large.")
    return total


def calculate_cost_per_portion(total_cost, portions):
    """Divide a recipe's total cost by its number of portions."""
    if not math.isfinite(total_cost) or total_cost < 0:
        raise ValueError("Total cost must be a non-negative finite number.")
    if type(portions) is not int or portions <= 0:
        raise ValueError("Portions must be a positive whole number.")

    return total_cost / portions
