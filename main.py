"""Interactive terminal interface for the food cost calculator."""

import math

from calculator import (
    calculate_ingredient_cost,
    calculate_recipe_cost,
    calculate_cost_per_portion,
)


def read_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Please enter a value.")


def read_number(prompt, allow_zero=False):
    while True:
        try:
            value = float(input(prompt).strip().replace(",", "."))
            if math.isfinite(value) and (value > 0 or (allow_zero and value == 0)):
                return value
        except ValueError:
            pass
        print("Please enter a valid number.")


def read_positive_integer(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
        except ValueError:
            pass
        print("Please enter a positive whole number.")


def main():
    print("FOOD COST CALCULATOR")
    recipe_name = read_text("Recipe name: ")
    portions = read_positive_integer("Number of portions: ")
    count = read_positive_integer("Number of ingredients: ")

    ingredients = []
    for index in range(count):
        print(f"\nIngredient {index + 1}/{count}")
        name = read_text("Name: ")
        unit = read_text("Unit (kg, L, pieces, etc.): ")
        quantity = read_number(f"Quantity in {unit}: ")
        unit_price = read_number(f"Price in CHF per {unit}: ", allow_zero=True)

        ingredients.append({
            "name": name,
            "unit": unit,
            "quantity": quantity,
            "unit_price": unit_price,
        })

    try:
        total = calculate_recipe_cost(ingredients)
        cost_per_portion = calculate_cost_per_portion(total, portions)
    except ValueError as error:
        print(f"Unable to calculate cost: {error}")
        return

    print(f"\nRECIPE: {recipe_name}")
    print("-" * 40)
    for ingredient in ingredients:
        cost = calculate_ingredient_cost(
            ingredient["quantity"], ingredient["unit_price"]
        )
        print(
            f'{ingredient["name"]}: {ingredient["quantity"]:g} '
            f'{ingredient["unit"]} - CHF {cost:.2f}'
        )

    print("-" * 40)
    print(f"Total ingredient cost: CHF {total:.2f}")
    print(f"Number of portions: {portions}")
    print(f"Cost per portion: CHF {cost_per_portion:.2f}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nCalculation cancelled.")
