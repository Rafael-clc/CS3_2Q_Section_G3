class Expense:
    def __init__(self, expense_id, name, amount, category, date, payment_method):
        self.expense_id=expense_id
        self.name=name
        self.amount=amount
        self.category=category
        self.date=date
        self.payment_method=payment_method

    def __str__(self):
        return f"{self.expense_id} - {self.name} - ₱{self.amount:.2f}"
