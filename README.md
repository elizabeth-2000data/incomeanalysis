# Income & Expense Survey Tool

A Flask-based survey application that collects participant income and expense data, stores it in MongoDB, processes it with a Python `User` class, and produces visualizations for a healthcare product-launch analysis.

## Architecture

- **Flask** — web form for data collection
- **MongoDB Atlas** — cloud document store for responses
- **Python `User` class** — domain model + CSV export
- **Jupyter + matplotlib/seaborn** — analysis and charts
- **python-pptx** — PowerPoint report export
- **AWS EC2 + Nginx + Gunicorn** — production hosting

## Local Setup

```bash
git clone https://github.com//income-survey.git
cd income-survey
python -m venv venv
source venv/Scripts/activate    # Windows Git Bash
# OR: source venv/bin/activate   # Mac/Linux
pip install -r requirements.txt
```

Create a `.env` file in the project root:
MONGO_URI=mongodb+srv://<user>:<pass>@cluster0.xxxxx.mongodb.net/

(Leave `MONGO_URI=` empty to use mongomock for local testing without a real DB.)

## Run the App

```bash
cd app
python app.py
```

Visit http://localhost:5000.

## Generate Analysis

```bash
python processing/seed.py             # populate Mongo with test data
python processing/export_csv.py       # export Mongo → CSV
cd analysis && jupyter notebook       # run the notebook
```

If MongoDB isn't available, use:

```bash
python processing/generate_csv_directly.py
```

## Deployment

Hosted on AWS EC2 at: `http://<YOUR_EC2_IP>` (update with your live URL)

## Project Structure
income-survey/
├── app/                  # Flask application
│   ├── app.py
│   ├── templates/
│   └── static/
├── processing/           # User class, seed, CSV export
├── analysis/             # Jupyter notebook + charts
├── data/                 # CSV output
├── deployment/           # nginx, systemd configs
├── requirements.txt
├── .env                  # (gitignored) MongoDB URI
└── README.md

