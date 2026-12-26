from flask import Flask, request, jsonify, render_template
from flask import Flask, request, jsonify
import pandas as pd
import joblib
from pathlib import Path

app = Flask(__name__)

# Load the trained ML model
BASE_DIR = Path(__file__).resolve().parent

package = joblib.load(BASE_DIR / "churn_model.pkl")

model = package["model"]
threshold = package["threshold"]
features = package["features"]
model_name = package["model_name"]

service_columns = [
    "PhoneService",
    "MultipleLines",
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies"
]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:
        data = request.get_json()

        # Feature engineering
        data["TotalServices"] = sum(
            data.get(col) == "Yes"
            for col in service_columns
        )

        # Convert input into DataFrame
        input_df = pd.DataFrame([data])

        # Convert numerical features
        numerical_columns = [
            "tenure",
            "MonthlyCharges",
            "TotalCharges",
            "SeniorCitizen",
            "TotalServices"
        ]

        for col in numerical_columns:
            input_df[col] = pd.to_numeric(input_df[col])

        # Maintain training feature order
        input_df = input_df[features]

        # Generate prediction
        probability = float(
            model.predict_proba(input_df)[0][1]
        )

        prediction = int(probability >= threshold)

        return jsonify({
            "prediction": prediction,
            "result": "Churn" if prediction == 1 else "No Churn",
            "churn_probability": round(probability * 100, 2),
            "threshold": round(threshold, 4),
            "model": model_name
        })

    except (KeyError, ValueError, TypeError):
        return jsonify({
            "error": "Missing or invalid customer input"
        }), 400


if __name__ == "__main__":
    app.run(port=5000)