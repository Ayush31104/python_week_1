# Python Expense Tracker

## Overview

The Expense Tracker is a simple Python-based application that helps users record and manage their daily expenses.

It allows users to add expenses, view all recorded expenses, calculate total spending, and check category-wise expenses.

The project uses Python for programming and CSV file handling for storing expense records.

## Project Structure

```text
expense_tracker/
│
├── main.py
├── expenses.csv
├── file_handler.py
└── README.md
```

## Features

1. **Add New Expense:** Enter the expense category, description, and amount.
2. **View All Expenses:** Display all previously recorded expenses.
3. **Calculate Total Expenses:** Calculate the total amount spent.
4. **Category-wise Expenses:** Display the total spending for each category.
5. **Exit:** Close the application.

## Technologies Used

- Python 3
- CSV File Handling
- Python Modules: `csv`, `os`, `datetime`

## How to Run the Project

**Step 1:** Make sure Python is installed on your computer.

**Step 2:** Open the project folder in VS Code.

**Step 3:** Open the terminal inside the `expense_tracker` folder.

**Step 4:** Run the following command:

```bash
python main.py
```

**Step 5:** Select an option from the displayed menu and start managing your expenses.

## Data Storage

All expense records are stored in `expenses.csv`.

Each expense contains:
- Date
- Category
- Description
- Amount

The CSV file allows expense records to remain saved even after closing the application.

## Learning Objectives

This project helps practice:

- Python functions
- Conditional statements
- Loops
- Lists and dictionaries
- File handling
- CSV operations
- Exception handling

## Conclusion

The Expense Tracker project demonstrates the use of basic Python programming concepts to develop a practical application for managing daily expenses.

**Language:** Python 3

**Project:** Python Week 1 Assignment