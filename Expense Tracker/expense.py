
import csv
import os
from datetime import datetime
from decimal import Decimal, InvalidOperation


# File will be stored in the same folder as main.py
FILE_NAME = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "expenses.csv"
)


class Expense:
    def __init__(self, date, category, description, amount):
        self.date = date
        self.category = category
        self.description = description
        self.amount = amount

    def display(self):
        print(
            f"{self.date:<12} "
            f"{self.category:<15} "
            f"{self.description:<25} "
            f"{self.amount:>10.2f}"
        )


class ExpenseTracker:
    def __init__(self):
        self.expenses = []
        self.load_expenses()

    # Load previous expenses from CSV file
    def load_expenses(self):
        try:
            with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    expense = Expense(
                        row["Date"],
                        row["Category"],
                        row["Description"],
                        Decimal(row["Amount"])
                    )

                    self.expenses.append(expense)

            print("Previous expenses loaded successfully.")

        except FileNotFoundError:
            # File does not exist during first run
            print("No previous expense file found. Starting fresh.")

        except (KeyError, ValueError, InvalidOperation, csv.Error):
            print("Error: Expense file contains invalid data.")

    # Save one expense to CSV file
    def save_expense(self, expense):
        file_exists = os.path.exists(FILE_NAME)
        file_is_empty = (
            not file_exists or os.path.getsize(FILE_NAME) == 0
        )

        try:
            with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
                fieldnames = [
                    "Date",
                    "Category",
                    "Description",
                    "Amount"
                ]

                writer = csv.DictWriter(
                    file,
                    fieldnames=fieldnames
                )

                # Write header only for a new or empty file
                if file_is_empty:
                    writer.writeheader()

                writer.writerow({
                    "Date": expense.date,
                    "Category": expense.category,
                    "Description": expense.description,
                    "Amount": str(expense.amount)
                })

        except OSError as error:
            print("Error saving expense:", error)
            return False

        return True

    # Add new expense
    def add_expense(self):
        print("\n--- Add Expense ---")

        date = input("Enter date (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date! Use YYYY-MM-DD format.")
            return

        category = input("Enter category: ").strip()

        if not category:
            print("Category cannot be empty.")
            return

        description = input("Enter description: ").strip()

        if not description:
            print("Description cannot be empty.")
            return

        try:
            amount = Decimal(input("Enter amount: ").strip())

            if not amount.is_finite() or amount <= 0:
                print("Amount must be a positive number.")
                return

        except InvalidOperation:
            print("Invalid amount! Please enter a number.")
            return

        expense = Expense(
            date,
            category,
            description,
            amount
        )

        # Save first, then add to memory
        if self.save_expense(expense):
            self.expenses.append(expense)
            print("Expense added successfully!")

    # Display all expenses
    def view_expenses(self):
        print("\n--- All Expenses ---")

        if not self.expenses:
            print("No expenses found.")
            return

        self.display_table(self.expenses)

    # Display expenses in a formatted table
    def display_table(self, expenses):
        print("-" * 70)

        print(
            f"{'Date':<12} "
            f"{'Category':<15} "
            f"{'Description':<25} "
            f"{'Amount':>10}"
        )

        print("-" * 70)

        for expense in expenses:
            expense.display()

        print("-" * 70)

    # Filter expenses by category
    def filter_by_category(self):
        category = input("Enter category to search: ").strip()

        if not category:
            print("Category cannot be empty.")
            return

        filtered_expenses = [
            expense for expense in self.expenses
            if expense.category.lower() == category.lower()
        ]

        if not filtered_expenses:
            print("No expenses found in this category.")
            return

        print(f"\nExpenses in category: {category}")
        self.display_table(filtered_expenses)

        total = sum(
            (expense.amount for expense in filtered_expenses),
            Decimal("0")
        )

        print(f"Category Total: {total:.2f}")

    # Calculate total expenses
    def calculate_total(self):
        total = sum(
            (expense.amount for expense in self.expenses),
            Decimal("0")
        )

        print(f"\nTotal Expenses: {total:.2f}")

    # Generate summary report
    def summary_report(self):
        print("\n===== Expense Summary =====")

        if not self.expenses:
            print("No expenses available for report.")
            return

        total = sum(
            (expense.amount for expense in self.expenses),
            Decimal("0")
        )

        highest = max(
            self.expenses,
            key=lambda expense: expense.amount
        )

        print("Total Entries:", len(self.expenses))
        print(f"Total Spent: {total:.2f}")

        print(
            f"Highest Expense: {highest.category} - "
            f"{highest.amount:.2f}"
        )

        # Category-wise totals
        category_totals = {}

        for expense in self.expenses:
            category = expense.category

            if category not in category_totals:
                category_totals[category] = Decimal("0")

            category_totals[category] += expense.amount

        print("\nCategory-wise Expenses:")

        for category, amount in category_totals.items():
            print(f"{category:<15} : {amount:.2f}")

        # Monthly summary
        monthly_totals = {}

        for expense in self.expenses:
            month = expense.date[:7]

            if month not in monthly_totals:
                monthly_totals[month] = Decimal("0")

            monthly_totals[month] += expense.amount

        print("\nMonthly Expenses:")

        for month, amount in sorted(monthly_totals.items()):
            print(f"{month} : {amount:.2f}")

    # Sort expenses by amount
    def sort_by_amount(self):
        if not self.expenses:
            print("No expenses found.")
            return

        sorted_expenses = sorted(
            self.expenses,
            key=lambda expense: expense.amount,
            reverse=True
        )

        print("\n--- Expenses Sorted by Amount ---")
        self.display_table(sorted_expenses)


# Main menu
def menu():
    tracker = ExpenseTracker()

    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter by Category")
        print("4. Calculate Total Expenses")
        print("5. Generate Summary Report")
        print("6. Sort Expenses by Amount")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            tracker.add_expense()

        elif choice == "2":
            tracker.view_expenses()

        elif choice == "3":
            tracker.filter_by_category()

        elif choice == "4":
            tracker.calculate_total()

        elif choice == "5":
            tracker.summary_report()

        elif choice == "6":
            tracker.sort_by_amount()

        elif choice == "7":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please select 1 to 7.")


if __name__ == "__main__":
    menu()
