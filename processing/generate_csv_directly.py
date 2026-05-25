import csv
import os
import random

random.seed(42)
CATS = ["utilities", "entertainment", "school_fees", "shopping", "healthcare"]
GENDERS = ["Male", "Female", "Other"]

rows = []
for _ in range(30):
    income = round(random.uniform(2000, 15000), 2)
    expenses = {c: round(random.uniform(0, 800), 2) for c in CATS}
    total_exp = round(sum(expenses.values()), 2)
    row = {
        "age": random.randint(18, 65),
        "gender": random.choices(GENDERS, weights=[0.48, 0.48, 0.04])[0],
        "total_income": income,
        "total_expenses": total_exp,
        "savings": round(income - total_exp, 2),
        **expenses,
    }
    rows.append(row)

output_dir = os.path.join(os.path.dirname(__file__), "..", "data")
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "survey_data.csv")

with open(output_path, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)

print(f"Wrote {len(rows)} rows to {output_path}")