
import csv
import os

# Get the location of the CSV file
FILE_NAME = os.path.join(os.path.dirname(__file__), "expenses.csv")


# Function to read expenses from CSV file
def read_expenses():

    expenses = []

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            expenses.append(row)

    return expenses


# Function to add a new expense
def add_expense(expense):

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["date", "category", "description", "amount"]
        )

        writer.writerow(expense)
