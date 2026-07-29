# Expense Tracker

A simple, realistic CLI expense tracker that lets you manage your personal spending. Data is securely persisted in a local CSV file.

## Features
- Add expenses with amount, category, and description
- View all expenses easily
- See a summary of your spending grouped by category
- Delete any expense by its unique ID
- Data persisted to a CSV file

## Technologies
- Python 3
- Standard `csv` module

## Installation

No extra dependencies required! Just clone the repo and run.

```b```bash
git clone <repo-url>
cd expense-tracker
```

## Usage

Start the interactive CLI loop:
```b```bash
python main.py
```

### Example

```text
=== 💰 EXPENSE TRACKER ===
1. Add an expense
2. View all expenses
3. View monthly summary
4. Delete an expense
5. Exit
Select an option (1-5): 1
```

## Project Structure
- `main.py`: The CLI entry point and menu loop.
- `expense.py`: Handles all data management and CSV operations.
- `expenses.csv`: Automatically generated to store your data.
