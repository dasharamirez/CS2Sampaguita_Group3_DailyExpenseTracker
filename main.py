
import json
import os

FILE_PATH = os.path.join("data", "expenses.json")


def load_expenses():
    with open(FILE_PATH, "r") as file:
        return json.load(file)


def save_expenses(expenses):
    with open(FILE_PATH, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    description = input("Enter description: ")
    category = input("Enter category: ")
    date = input("Enter date (YYYY-MM-DD): ")

    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid amount.")
        return

    new_id = max([expense["id"] for expense in expenses], default=0) + 1

    expense = {
        "id": new_id,
        "date": date,
        "description": description,
        "category": category,
        "amount": amount
    }

    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added successfully!")


def view_records(expenses):
    if not expenses:
        print("No expense records found.")
        return

    for expense in expenses:
        print(expense)


def update_expense(expenses):
    view_records(expenses)

    try:
        expense_id = int(input("Enter the ID to update: "))
    except ValueError:
        print("Invalid ID.")
        return

    for expense in expenses:
        if expense["id"] == expense_id:
            expense["description"] = input("New description: ")
            expense["category"] = input("New category: ")
            expense["date"] = input("New date: ")

            try:
                amount = float(input("New amount: "))
                if amount <= 0:
                    print("Amount must be greater than zero.")
                    return
            except ValueError:
                print("Invalid amount.")
                return

            expense["amount"] = amount
            save_expenses(expenses)
            print("Expense updated!")
            return

    print("Expense not found.")


def delete_expense(expenses):
    view_records(expenses)

    try:
        expense_id = int(input("Enter the ID to delete: "))
    except ValueError:
        print("Invalid ID.")
        return

    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            save_expenses(expenses)
            print("Expense deleted!")
            return

    print("Expense not found.")


def view_summary(expenses):
    total = sum(expense["amount"] for expense in expenses)

    print("Total spending:", total)

    categories = {}

    for expense in expenses:
        category = expense["category"]
        categories[category] = categories.get(category, 0) + expense["amount"]

    print("Spending by category:")
    for category, amount in categories.items():
        print(category, ":", amount)

    if expenses:
        highest = max(expenses, key=lambda expense: expense["amount"])
        print("Highest expense:", highest["description"], "-", highest["amount"])


def main():
    expenses = load_expenses()

    while True:
        print("\nDAILY EXPENSE TRACKER")
        print("1. Add Expense")
        print("2. View Records")
        print("3. Update Expense")
        print("4. Delete Expense")
        print("5. View Summary")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_records(expenses)
        elif choice == "3":
            update_expense(expenses)
        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
            view_summary(expenses)
        elif choice == "6":
            print("Thank you for using the tracker!")
            break
        else:
            print("Invalid choice. Try again.")


main()
