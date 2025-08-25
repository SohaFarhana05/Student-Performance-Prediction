# Student Performance Prediction

Motivation
- A tiny, cute project that predicts student final grades from attendance, study hours, motivation, and previous grade. Nice for portfolios and learning ML basics.

Tech stack
- Python, pandas, scikit-learn, joblib

Quick start
1. Create and activate a virtualenv (recommended):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the tiny pipeline:

```bash
python run.py
```

What this repo contains
- `data/student_data.csv` — tiny synthetic dataset.
- `src/` — preprocessing, training, evaluation.
- `models/` — where the trained model is saved.

Notes
- This is intentionally small. To expand: add cross-validation, feature engineering, or a simple Streamlit UI.

Frontend
- A lightweight Flask frontend is included at `app.py` and serves a small HTML form at `/` where you can enter new student features and get a predicted `final_grade` from the trained model.

To run the Flask app after installing dependencies and running the training pipeline:

```bash
# make sure model exists (runs training):
python run.py

# start the Flask app:
FLASK_APP=app.py flask run
```
