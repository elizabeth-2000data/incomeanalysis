import csv
import os
from dotenv import load_dotenv
from user import User

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env"))

MONGO_URI = os.getenv("MONGO_URI", "")
if MONGO_URI:
    from pymongo import MongoClient
    client = MongoClient(MONGO_URI)
else:
    import mongomock
    client = mongomock.MongoClient()
    print("[WARN] Using mongomock -- collection will be empty unless seeded in same script.")

collection = client["survey_db"]["responses"]

# Loop through collected data and store in a CSV
users = [User.from_mongo(doc) for doc in collection.find()]
rows = [u.to_row() for u in users]

output_dir = os.path.join(os.path.dirname(__file__), "..", "data")
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "survey_data.csv")

if rows:
    fieldnames = list(rows[0].keys())
    with open(output_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Exported {len(rows)} records to {output_path}")
else:
    print("No records found.")