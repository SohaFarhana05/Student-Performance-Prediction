from flask import Flask, render_template, request, jsonify
import joblib
import os
import numpy as np

app = Flask(__name__)
MODEL_PATH = os.path.join(os.path.dirname(__file__), "models", "linear_regression.joblib")
model = None


def load_model():
    global model
    if model is None:
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(f"Model not found at {MODEL_PATH}. Run python run.py first.")
        model = joblib.load(MODEL_PATH)
    return model


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.form or request.json or {}
    try:
        attendance = float(data.get("attendance", 0.75))
        study_hours = float(data.get("study_hours", 2.5))
        motivation = float(data.get("motivation", 6))
        previous_grade = float(data.get("previous_grade", 70))
    except Exception as e:
        return jsonify({"error": "Invalid input types", "detail": str(e)}), 400

    m = load_model()
    X = np.array([[attendance, study_hours, motivation, previous_grade]])
    pred = m.predict(X)[0]
    return jsonify({"predicted_final_grade": float(pred)})


if __name__ == "__main__":
    app.run(debug=True,port=8080)
