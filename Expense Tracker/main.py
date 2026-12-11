
from datetime import date
from file_handler import read_expenses, add_expense


# Function to add a new expense
def add_new_expense():

    print("\n--- Add New Expense ---")

    category = input("Enter expense category: ")
    description = input("Enter expense description: ")

    # Check whether fields are empty
    if category.strip() == "" or description.strip() == "":
        print("Category and description cannot be empty!")
        return

    try:
        amount = float(input("Enter expense amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    # Get today's date
    expense_date = date.today().isoformat()

    # Create expense dictionary
    expense = {
        "date": expense_date,
        "category": category,
        "description": description,
        "amount": amount
    }

    # Save expense to CSV
    add_expense(expense)

    print("Expense added successfully!")


# Function to display all expenses
def view_expenses():

    print("\n--- All Expenses ---")

    expenses = read_expenses()

    if len(expenses) == 0:
        print("No expenses found!")
        return

    for expense in expenses:

        print("-------------------------")
        print("Date:", expense["date"])
        print("Category:", expense["category"])
        print("Description:", expense["description"])
        print("Amount: Rs.", expense["amount"])


# Function to calculate total expenses
def total_expenses():

    expenses = read_expenses()

    total = 0

    for expense in expenses:
        total += float(expense["amount"])

    print("\n--- Total Expenses ---")
    print("Total Amount Spent: Rs.", total)


# Function to display category-wise expenses
def category_wise_expenses():

    expenses = read_expenses()

    category_total = {}

    for expense in expenses:

        category = expense["category"]
        amount = float(expense["amount"])

        if category in category_total:
            category_total[category] += amount
        else:
            category_total[category] = amount

    print("\n--- Category Wise Expenses ---")

    if len(category_total) == 0:
        print("No expenses found!")
        return

    for category, amount in category_total.items():

        print(category, ":", "Rs.", amount)


# Main menu function
def main():

    while True:

        print("\n==============================")
        print("       EXPENSE TRACKER")
        print("==============================")

        print("1. Add New Expense")
        print("2. View All Expenses")
        print("3. Calculate Total Expenses")
        print("4. Category-wise Expenses")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "1":
            add_new_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_expenses()

        elif choice == "4":
            category_wise_expenses()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")


# Start the application
if __name__ == "__main__":
    main()