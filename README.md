# Food Cost Calculator

A beginner-friendly Python command-line tool for calculating ingredient costs, total recipe cost and cost per portion in Swiss francs (CHF).

## Motivation

Inspired by practical food-cost management in professional catering, this learning project explores how a repetitive calculation can be represented and automated using Python. It uses illustrative data only, not company or supplier records.

## Version 1

- Enter a recipe name, portion count and multiple ingredients.
- Specify a quantity, unit and price per unit for each ingredient.
- Calculate each ingredient's cost, the total and cost per portion.
- Validate basic numerical inputs and display results in CHF.

Quantity and price must use matching units: for example, 500 g at CHF 8/kg must be entered as 0.5 kg at CHF 8/kg. This version does not convert units automatically.

## Getting started

Requires Python 3. No third-party packages are needed.

```bash
git clone https://github.com/CFD-Raul/food-cost-calculator.git
cd food-cost-calculator
python main.py
```

On systems where Python 3 is launched with `python3`, use `python3 main.py` instead.

### Example

| Ingredient | Quantity | Unit price | Cost |
| --- | ---: | ---: | ---: |
| Chicken | 2 kg | CHF 12/kg | CHF 24.00 |
| Coconut milk | 2 L | CHF 3/L | CHF 6.00 |
| Vegetables | 1 kg | CHF 12/kg | CHF 12.00 |

For 10 portions, the total is CHF 42.00 and the cost per portion is CHF 4.20.

## Project structure

- `main.py` — terminal input and output.
- `calculator.py` — reusable calculation functions.
- `test_calculator.py` — basic automated tests.
- `.gitignore` — excludes local Python and editor files.

Run the tests:

```bash
python -m unittest -v
```

## Learning objectives

Practice functions, lists, dictionaries, loops, conditionals, input validation, modular code and basic testing.

This initial implementation was prepared with AI assistance as a starting point for hands-on study, review and further development.

## Limitations and next steps

This version estimates direct ingredient costs only. It does not include labor, waste, overhead, taxes or selling prices. It uses floating-point arithmetic and rounds the display to two decimal places; it is not intended for accounting-grade calculations.

Potential improvements include unit conversion, food-cost percentage, CSV import/export and decimal-based currency calculations.
