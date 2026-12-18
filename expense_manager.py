import json
import os
from transaction import Transaction


class ExpenseManager:
    def __init__(self, filename="transactions.json"):
        self.filename = filename
        self.transactions = []
        self.load_transactions()

    def load_transactions(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as file:
                    data = json.load(file)

                self.transactions = [
                    Transaction.from_dict(item) for item in data
                ]

            except (json.JSONDecodeError, KeyError, TypeError):
                self.transactions = []

    def save_transactions(self):
        with open(self.filename, "w") as file:
            data = [item.to_dict() for item in self.transactions]
            json.dump(data, file, indent=4)

    def add_transaction(self, transaction):
        self.transactions.append(transaction)
        self.save_transactions()

    def show_transactions(self):
        if not self.transactions:
            print("No transactions found.")
            return

        for transaction in self.transactions:
            print(transaction)

    def search_transaction(self, transaction_id):
        for transaction in self.transactions:
            if transaction.transaction_id == transaction_id:
                return transaction

        return None

    def delete_transaction(self, transaction_id):
        transaction = self.search_transaction(transaction_id)

        if transaction:
            self.transactions.remove(transaction)
            self.save_transactions()
            return True

        return False

    def total_income(self):
        return sum(
            item.amount for item in self.transactions
            if item.transaction_type == "income"
        )

    def total_expenses(self):
        return sum(
            item.amount for item in self.transactions
            if item.transaction_type == "expense"
        )

    def balance(self):
        return self.total_income() - self.total_expenses()