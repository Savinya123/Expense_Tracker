import json
import matplotlib.pyplot as plt

# Load saved expenses
try:
    with open("expenses.json", "r") as file:
        expenses = json.load(file)
except:
    expenses = []

while True:
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Delete Expense")
    print("5. Category Report")
    print("6. Show Graph")
    print("7. Exit")

    choice = input("Choose option: ")

    # Add Expense
    if choice == "1":
        category = input("Enter category (Food/Travel/Shopping/etc): ")
        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))

        expenses.append({
            "category": category,
            "name": name,
            "amount": amount
        })

        # Save to JSON
        with open("expenses.json", "w") as file:
            json.dump(expenses, file)

        print("Expense added ✅")

    # View Expenses
    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses yet 😄")
        else:
            print("\nYour Expenses:")
            for expense in expenses:
                print(
                    expense["category"],
                    "-",
                    expense["name"],
                    "- ₹",
                    expense["amount"]
                )

    # Total Expense
    elif choice == "3":
        total = 0

        for expense in expenses:
            total += expense["amount"]

        print("💸 Total Expense = ₹", total)

    # Delete Expense
    elif choice == "4":
        if len(expenses) == 0:
            print("No expenses to delete 😄")
        else:
            print("\nYour Expenses:")
            for i, expense in enumerate(expenses, start=1):
                print(
                    i,
                    expense["category"],
                    "-",
                    expense["name"],
                    "- ₹",
                    expense["amount"]
                )

            num = int(input("Enter expense number to delete: "))

            if 1 <= num <= len(expenses):
                deleted = expenses.pop(num - 1)

                with open("expenses.json", "w") as file:
                    json.dump(expenses, file)

                print("Deleted:", deleted["name"], "❌")
            else:
                print("Invalid number 😢")

    # Category Report
    elif choice == "5":
        report = {}

        for expense in expenses:
            category = expense["category"]

            if category in report:
                report[category] += expense["amount"]
            else:
                report[category] = expense["amount"]

        print("\n📊 Category Report:")
        for category, total in report.items():
            print(category, ": ₹", total)

    # Show Graph
    elif choice == "6":
        report = {}

        for expense in expenses:
            category = expense["category"]

            if category in report:
                report[category] += expense["amount"]
            else:
                report[category] = expense["amount"]

        categories = list(report.keys())
        amounts = list(report.values())

        plt.bar(categories, amounts)
        plt.xlabel("Category")
        plt.ylabel("Amount (₹)")
        plt.title("Expense Tracker Report")
        plt.show()

    # Exit
    elif choice == "7":
        print("Goodbye 👋")
        break

    else:
        print("Invalid choice 😢")