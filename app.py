from flask import Flask, render_template, request
import pickle
import pandas as pd
import numpy as np
from pathlib import Path

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "Binary_class.pkl"
DATA_PATH = BASE_DIR / "heart_disease.csv"

# Load the trained model
with open('Binary_class.pkl', "rb") as model_file:
    model = pickle.load(model_file)

# Used only as a fallback if the user leaves Fasting_Blood_Sugar blank
data = pd.read_csv(DATA_PATH)
FASTING_BLOOD_SUGAR_MEDIAN = float(data["Fasting_Blood_Sugar"].median())

# These mappings assume the categorical columns were encoded with
# sklearn LabelEncoder (alphabetical order). They MUST match the encoding
# used when Binary_class.pkl was trained.
CATEGORY_MAPS = {
    "Gender": {"Female": 0, "Male": 1},
    "Exercise_Habits": {"High": 0, "Low": 1, "Medium": 2},
    "Smoking": {"No": 0, "Yes": 1},
    "Family_Heart_Disease": {"No": 0, "Yes": 1},
    "Diabetes": {"No": 0, "Yes": 1},
    "High_Blood_Pressure": {"No": 0, "Yes": 1},
    "Low_HDL_Cholesterol": {"No": 0, "Yes": 1},
    "High_LDL_Cholesterol": {"No": 0, "Yes": 1},
    "Alcohol_Consumption": {"High": 0, "Low": 1, "Medium": 2},
    "Stress_Level": {"High": 0, "Low": 1, "Medium": 2},
    "Sugar_Consumption": {"High": 0, "Low": 1, "Medium": 2},
}

NUMERIC_FIELDS = [
    "Age", "Blood_Pressure", "Cholesterol_Level", "BMI",
    "Sleep_Hours", "Triglyceride_Level", "Fasting_Blood_Sugar",
    "CRP_Level", "Homocysteine_Level"
]

FEATURE_ORDER = [
    "Age", "Gender", "Blood_Pressure", "Cholesterol_Level",
    "Exercise_Habits", "Smoking", "Family_Heart_Disease", "Diabetes",
    "BMI", "High_Blood_Pressure", "Low_HDL_Cholesterol",
    "High_LDL_Cholesterol", "Alcohol_Consumption", "Stress_Level",
    "Sleep_Hours", "Sugar_Consumption", "Triglyceride_Level",
    "Fasting_Blood_Sugar", "CRP_Level", "Homocysteine_Level"
]

def get_numeric_value(form, field):
    raw_value = form.get(field, "").strip()
    if field == "Fasting_Blood_Sugar" and raw_value == "":
        return FASTING_BLOOD_SUGAR_MEDIAN
    if raw_value == "":
        raise ValueError(f"Please enter {field.replace('_', ' ')}.")
    value = float(raw_value)
    if not np.isfinite(value):
        raise ValueError(f"Enter a valid number for {field.replace('_', ' ')}.")
    return value

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    error = None
    submitted = {}

    if request.method == "POST":
        submitted = request.form.to_dict()
        try:
            values = {}

            for field in NUMERIC_FIELDS:
                values[field] = get_numeric_value(request.form, field)

            for field, mapping in CATEGORY_MAPS.items():
                selected = request.form.get(field, "")
                if selected not in mapping:
                    raise ValueError(f"Please select a valid value for {field.replace('_', ' ')}.")
                values[field] = mapping[selected]

            # Arrange the 20 values in exactly the order expected by the model
            input_df = pd.DataFrame(
                [[values[column] for column in FEATURE_ORDER]],
                columns=FEATURE_ORDER
            )

            result = int(model.predict(input_df)[0])
            prediction = "Heart disease detected by the model" if result == 1 else "No heart disease detected by the model"

        except ValueError as exc:
            error = str(exc)
        except Exception as exc:
            error = f"Prediction failed: {exc}"

    return render_template(
        "index.html",
        prediction=prediction,
        error=error,
        submitted=submitted
    )

if __name__ == "__main__":
    app.run(debug=True)
