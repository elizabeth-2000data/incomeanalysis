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

## Deployment

The application was prepared for AWS EC2 deployment with full Nginx + Gunicorn + systemd 
configuration. An EC2 instance (Ubuntu, t3.micro) was successfully launched in the 
eu-north-1 (Stockholm) region, packages were installed, and the application code was 
ready to clone. SSH access was lost mid-deployment due to AWS session credential 
issues that could not be resolved within the assignment timeframe.

The application has been fully tested locally and runs end-to-end:
- Flask web form collects user data
- MongoDB stores survey responses (Atlas-ready, mongomock fallback for local dev)
- Python User class processes submissions into CSV
- Jupyter notebook generates visualizations and exports to PowerPoint

Deployment files included in /deployment/ directory:
- nginx.conf — reverse proxy configuration
- survey.service — systemd unit file for production
- Step-by-step deployment instructions documented below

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

