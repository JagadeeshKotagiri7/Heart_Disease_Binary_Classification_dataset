
from flask import Flask, render_template, request
import pickle
import pandas as pd
import numpy as np
from pathlib import Path

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent

# Load trained KNN model
MODEL_PATH = BASE_DIR / "Binary_class.pkl"

with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)

# Dataset fasting blood sugar median
FASTING_BLOOD_SUGAR_MEDIAN = 120.0

# Categorical encoding
CATEGORY_MAPS = {
    "Gender": {"Female": 0, "Male": 1},
    "Exercise_Habits": {
        "High": 0, "Low": 1, "Medium": 2
    },
    "Smoking": {"No": 0, "Yes": 1},
    "Family_Heart_Disease": {"No": 0, "Yes": 1},
    "Diabetes": {"No": 0, "Yes": 1},
    "High_Blood_Pressure": {"No": 0, "Yes": 1},
    "Low_HDL_Cholesterol": {"No": 0, "Yes": 1},
    "High_LDL_Cholesterol": {"No": 0, "Yes": 1},
    "Alcohol_Consumption": {
        "High": 0, "Low": 1, "Medium": 2
    },
    "Stress_Level": {
        "High": 0, "Low": 1, "Medium": 2
    },
    "Sugar_Consumption": {
        "High": 0, "Low": 1, "Medium": 2
    }
}

NUMERIC_FIELDS = [
    "Age",
    "Blood_Pressure",
    "Cholesterol_Level",
    "BMI",
    "Sleep_Hours",
    "Triglyceride_Level",
    "Fasting_Blood_Sugar",
    "CRP_Level",
    "Homocysteine_Level"
]

FEATURE_ORDER = [
    "Age", "Gender", "Blood_Pressure",
    "Cholesterol_Level", "Exercise_Habits",
    "Smoking", "Family_Heart_Disease",
    "Diabetes", "BMI", "High_Blood_Pressure",
    "Low_HDL_Cholesterol", "High_LDL_Cholesterol",
    "Alcohol_Consumption", "Stress_Level",
    "Sleep_Hours", "Sugar_Consumption",
    "Triglyceride_Level", "Fasting_Blood_Sugar",
    "CRP_Level", "Homocysteine_Level"
]


@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None
    error = None
    submitted = {}

    if request.method == "POST":

        submitted = request.form.to_dict()

        try:
            values = {}

            # Read numerical inputs
            for field in NUMERIC_FIELDS:

                raw = request.form.get(field, "").strip()

                if field == "Fasting_Blood_Sugar" and raw == "":
                    values[field] = FASTING_BLOOD_SUGAR_MEDIAN
                else:
                    if raw == "":
                        raise ValueError(
                            f"Please enter {field.replace('_', ' ')}"
                        )

                    number = float(raw)

                    if not np.isfinite(number):
                        raise ValueError(
                            f"Invalid value for {field}"
                        )

                    values[field] = number

            # Read categorical inputs
            for field, mapping in CATEGORY_MAPS.items():

                selected = request.form.get(field, "")

                if selected not in mapping:
                    raise ValueError(
                        f"Please select a valid {field}"
                    )

                values[field] = mapping[selected]

            # Arrange exactly 20 features
            input_data = pd.DataFrame(
                [[values[column] for column in FEATURE_ORDER]],
                columns=FEATURE_ORDER
            )

            # Generate prediction
            result = model.predict(input_data)[0]

            if result == 1:
                prediction = (
                    "Heart disease detected by the model"
                )
            else:
                prediction = (
                    "No heart disease detected by the model"
                )

        except Exception as e:
            error = str(e)

    return render_template(
        "index.html",
        prediction=prediction,
        error=error,
        submitted=submitted
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
