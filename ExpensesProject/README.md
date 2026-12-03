# Expenses Project (`ExpensesProject`)

A Python expense tracker with JSON persistence that fetches current market rates via `myNewApi.py` and applies them to expense calculations in `ExpenseJson.py`.

## Overview
- **`myNewApi.py`**: Handles fetching current market conversion/rate values.
- **`ExpenseJson.py`**: Imports rate functionality from `myNewApi.py`, calculates/converts expenses using those rates, and persists expense records to JSON.

## How They Work Together
1. `myNewApi.py` retrieves the current market rate.
2. `ExpenseJson.py` imports that rate and multiplies/converts your expense figures as needed.
3. Expense data is saved to and loaded from JSON so records persist across runs.

## How to Run
1. Open a terminal in the `ExpensesProject` folder:
   ```bash
    python ExpenseJson.py
   

## What I Built & Practiced
- Splitting responsibilities into modular Python files (myNewApi.py for rate fetching and ExpenseJson.py for expense logic and JSON storage).
- Importing helper/API logic across modules and working with live rates alongside persistent JSON data.