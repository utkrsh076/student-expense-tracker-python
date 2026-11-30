# Student Expense Tracker and Budget Manager
# CTP - 2026CSAE100
# Beginner-friendly project

import json

expenses = []
budget = 0


class Expense:
    def __init__(self, amount, category, description):
        self.amount = amount
        self.category = category
        self.description = description

    def show(self):
        print("Rs.", self.amount, "|", self.category, "|", self.description)


def save_data():
    data = {
        "budget": budget,
        "expenses": [
            {"amount": e.amount, "category": e.category,
             "description": e.description}
            for e in expenses
        ]
    }
    with open("expenses.json", "w") as file:
        json.dump(data, file, indent=4)


def load_data():
    global budget
    try:
        with open("expenses.json", "r") as file:
            data = json.load(file)
            budget = data["budget"]
            for item in data["expenses"]:
                expenses.append(
                    Expense(item["amount"], item["category"],
                           item["description"])
                )
    except FileNotFoundError:
        pass


def add_expense():
    try:
        amount = float(input("Enter amount: Rs. "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        category = input("Enter category (Food/Travel/Shopping/Other): ")
        description = input("Enter description: ")

        expense = Expense(amount, category, description)
        expenses.append(expense)
        save_data()
        print("Expense added successfully.")

    except ValueError:
        print("Please enter a valid amount.")


def view_expenses():
    if len(expenses) == 0:
        print("No expenses recorded.")
    else:
        for expense in expenses:
            expense.show()


def show_total():
    total = 0
    for expense in expenses:
        total = total + expense.amount
    print("Total spending: Rs.", total)


def set_budget():
    global budget
    try:
        budget = float(input("Enter monthly budget: Rs. "))
        if budget < 0:
            print("Budget cannot be negative.")
            budget = 0
        save_data()
        print("Budget saved.")
    except ValueError:
        print("Please enter a valid number.")


def show_report():
    total = 0
    for expense in expenses:
        total += expense.amount

    print("Monthly budget: Rs.", budget)
    print("Total spending: Rs.", total)
    print("Remaining budget: Rs.", budget - total)


load_data()

while True:
    print("\n--- STUDENT EXPENSE TRACKER ---")
    print("1. Add expense")
    print("2. View expenses")
    print("3. Show total spending")
    print("4. Set budget")
    print("5. View budget report")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        show_total()
    elif choice == "4":
        set_budget()
    elif choice == "5":
        show_report()
    elif choice == "0":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Please select 0 to 5.")
