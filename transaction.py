class Transaction:
    def __init__(self, transaction_id, title, amount, category, transaction_type, date):
        self.transaction_id = transaction_id
        self.title = title
        self.amount = amount
        self.category = category
        self.transaction_type = transaction_type
        self.date = date

    def to_dict(self):
        return {
            "transaction_id": self.transaction_id,
            "title": self.title,
            "amount": self.amount,
            "category": self.category,
            "transaction_type": self.transaction_type,
            "date": self.date
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["transaction_id"],
            data["title"],
            data["amount"],
            data["category"],
            data["transaction_type"],
            data["date"]
        )

    def __str__(self):
        return (
            f"ID: {self.transaction_id} | "
            f"Title: {self.title} | "
            f"Amount: {self.amount} | "
            f"Category: {self.category} | "
            f"Type: {self.transaction_type} | "
            f"Date: {self.date}"
        )