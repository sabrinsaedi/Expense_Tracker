from expense_manager import ExpenseManager
from transaction import Transaction
from datetime import datetime


def main():
    manager = ExpenseManager()

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. Show All Transactions")
        print("4. Search Transaction")
        print("5. Delete Transaction")
        print("6. Show Financial Summary")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice in ["1", "2"]:
            title = input("Enter title: ").strip()
            category = input("Enter category: ").strip()

            try:
                amount = float(input("Enter amount: "))

                if amount <= 0:
                    print("Amount must be greater than zero.")
                    continue

            except ValueError:
                print("Please enter a valid number.")
                continue

            transaction_type = "income" if choice == "1" else "expense"

            transaction_id = f"T{len(manager.transactions) + 1:03d}"
            date = datetime.now().strftime("%Y-%m-%d")

            transaction = Transaction(
                transaction_id,
                title,
                amount,
                category,
                transaction_type,
                date
            )

            manager.add_transaction(transaction)
            print("Transaction added successfully!")

        elif choice == "3":
            manager.show_transactions()

        elif choice == "4":
            transaction_id = input("Enter transaction ID: ").strip()
            transaction = manager.search_transaction(transaction_id)

            if transaction:
                print(transaction)
            else:
                print("Transaction not found.")

        elif choice == "5":
            transaction_id = input("Enter transaction ID: ").strip()

            if manager.delete_transaction(transaction_id):
                print("Transaction deleted successfully!")
            else:
                print("Transaction not found.")

        elif choice == "6":
            print("\n===== FINANCIAL SUMMARY =====")
            print(f"Total Income: {manager.total_income():.2f}")
            print(f"Total Expenses: {manager.total_expenses():.2f}")
            print(f"Balance: {manager.balance():.2f}")

        elif choice == "7":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()