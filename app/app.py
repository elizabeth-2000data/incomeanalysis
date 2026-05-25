from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# MongoDB connection with mongomock fallback for local dev without Atlas
MONGO_URI = os.getenv("MONGO_URI", "")
if MONGO_URI:
    from pymongo import MongoClient
    client = MongoClient(MONGO_URI)
    print("[INFO] Connected to MongoDB")
else:
    import mongomock
    client = mongomock.MongoClient()
    print("[WARN] Using mongomock (in-memory). Set MONGO_URI in .env for persistent storage.")

db = client["survey_db"]
collection = db["responses"]

EXPENSE_CATEGORIES = ["utilities", "entertainment", "school_fees", "shopping", "healthcare"]


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", categories=EXPENSE_CATEGORIES)


@app.route("/submit", methods=["POST"])
def submit():
    expenses = {}
    for cat in EXPENSE_CATEGORIES:
        if request.form.get(f"chk_{cat}"):
            amount = request.form.get(f"amt_{cat}", "0")
            try:
                expenses[cat] = float(amount) if amount else 0.0
            except ValueError:
                expenses[cat] = 0.0
        else:
            expenses[cat] = 0.0

    doc = {
        "age": int(request.form.get("age", 0)),
        "gender": request.form.get("gender"),
        "total_income": float(request.form.get("total_income", 0)),
        "expenses": expenses,
        "submitted_at": datetime.utcnow(),
    }
    collection.insert_one(doc)
    return redirect(url_for("thanks"))


@app.route("/thanks")
def thanks():
    return render_template("thanks.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)