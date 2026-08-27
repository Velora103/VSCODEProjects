expenses = []

def add_expense():
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))

    expense = {
        "name": name,
        "amount": amount
    }

    expenses.append(expense)
    print("Expense added successfully!\n")


def view_expenses():
    if len(expenses) == 0:
        print("No expenses recorded.\n")
        return

    print("\nYour Expenses:")
    total = 0

    for expense in expenses:
        print(expense["name"], "-", expense["amount"])
        total += expense["amount"]

    print("Total spent:", total)
    print()


def main():
    while True:
        print("===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.\n")


main()