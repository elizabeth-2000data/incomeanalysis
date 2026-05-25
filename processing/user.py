class User:
    """Represents a single survey participant."""

    def __init__(self, age, gender, total_income, expenses, submitted_at=None):
        self.age = age
        self.gender = gender
        self.total_income = total_income
        self.expenses = expenses or {}
        self.submitted_at = submitted_at

    @property
    def total_expenses(self):
        return sum(self.expenses.values())

    @property
    def savings(self):
        return self.total_income - self.total_expenses

    def to_row(self):
        """Flatten into a CSV-friendly dict."""
        row = {
            "age": self.age,
            "gender": self.gender,
            "total_income": self.total_income,
            "total_expenses": round(self.total_expenses, 2),
            "savings": round(self.savings, 2),
        }
        row.update(self.expenses)
        return row

    @classmethod
    def from_mongo(cls, doc):
        return cls(
            age=doc.get("age"),
            gender=doc.get("gender"),
            total_income=doc.get("total_income"),
            expenses=doc.get("expenses", {}),
            submitted_at=doc.get("submitted_at"),
        )

    def __repr__(self):
        return f"User(age={self.age}, gender={self.gender}, income={self.total_income})"


if __name__ == "__main__":
    # Quick sanity check
    u = User(age=30, gender="Female", total_income=5000,
             expenses={"utilities": 200, "entertainment": 100, "school_fees": 0,
                       "shopping": 50, "healthcare": 150})
    print(u)
    print(u.to_row())
    assert u.total_expenses == 500
    assert u.savings == 4500
    print("User class works correctly")