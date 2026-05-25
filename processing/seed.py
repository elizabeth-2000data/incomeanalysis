import os
import random
from datetime import datetime
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env"))

MONGO_URI = os.getenv("MONGO_URI", "")
if MONGO_URI:
    from pymongo import MongoClient
    client = MongoClient(MONGO_URI)
else:
    import mongomock
    client = mongomock.MongoClient()
    print("[WARN] Using mongomock -- data will not persist after script exits.")

collection = client["survey_db"]["responses"]

CATS = ["utilities", "entertainment", "school_fees", "shopping", "healthcare"]
GENDERS = ["Male", "Female", "Other"]

random.seed(42)

for _ in range(30):
    doc = {
        "age": random.randint(18, 65),
        "gender": random.choices(GENDERS, weights=[0.48, 0.48, 0.04])[0],
        "total_income": round(random.uniform(2000, 15000), 2),
        "expenses": {c: round(random.uniform(0, 800), 2) for c in CATS},
        "submitted_at": datetime.utcnow(),
    }
    collection.insert_one(doc)

print(f"Seeded 30 records. Total now: {collection.count_documents({})}")