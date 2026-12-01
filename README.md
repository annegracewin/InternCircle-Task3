# Project 03 — Personal Expense Tracker with CSV

A persistent, menu-driven expense tracker using Python's built-in `csv` module.

## Features
- Add expenses with date, amount, category, description, and payment method.
- List all expenses and filter by category or date range.
- Monthly/category summaries and total spending.
- CSV export is human-readable and opens in Excel.
- Validates amounts and dates; creates the data file automatically.

## Run
```bash
python main.py
```
No external packages required. Data is saved to `data/expenses.csv` beside the program. A sample dataset is included as `sample_expenses.csv`; copy it into `data/expenses.csv` if you want to explore existing records.
