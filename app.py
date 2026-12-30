
import os
import joblib
import numpy as np

from flask import Flask, request, render_template_string

# --------------------------------
# Flask application
# --------------------------------

app = Flask(__name__)

# Model file location
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "naive.pkl")

# Load trained model
model = joblib.load(MODEL_PATH)

# --------------------------------
# HTML page
# --------------------------------

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Loan Approval Prediction</title>

    <style>
        * {
            box-sizing: border-box;
        }

        body {
            font-family: Arial, sans-serif;
            background: #f3f5f7;
            color: #263238;
            margin: 0;
            padding: 30px 15px;
        }

        .container {
            max-width: 900px;
            margin: auto;
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 3px 15px rgba(0,0,0,0.07);
        }

        h1 {
            text-align: center;
            color: #243746;
            margin-bottom: 8px;
        }

        .subtitle {
            text-align: center;
            color: #718096;
            margin-bottom: 30px;
        }

        h2 {
            font-size: 19px;
            color: #34495e;
            border-bottom: 1px solid #e2e8f0;
            padding-bottom: 10px;
            margin-top: 30px;
        }

        .form-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 18px;
        }

        label {
            display: block;
            font-weight: bold;
            font-size: 13px;
            margin-bottom: 7px;
        }

        input {
            width: 100%;
            padding: 12px;
            border: 1px solid #cbd5e0;
            border-radius: 6px;
            font-size: 14px;
        }

        input:focus {
            outline: none;
            border-color: #526f8a;
        }

        button {
            width: 100%;
            padding: 14px;
            margin-top: 30px;
            background: #34495e;
            color: white;
            border: none;
            border-radius: 6px;
            font-size: 16px;
            cursor: pointer;
        }

        button:hover {
            background: #243746;
        }

        .result {
            margin-top: 30px;
            padding: 22px;
            background: #eef3f7;
            border-radius: 8px;
        }

        .result h2 {
            margin-top: 0;
        }

        .probability {
            margin-top: 15px;
        }

        .bar {
            height: 12px;
            background: #dce3e9;
            border-radius: 10px;
            overflow: hidden;
            margin-top: 6px;
        }

        .fill {
            height: 100%;
            background: #526f8a;
        }

        .error {
            background: #fff0f0;
            color: #a52a2a;
            padding: 12px;
            border-radius: 6px;
            margin-top: 20px;
        }

        .note {
            color: #718096;
            font-size: 12px;
            margin-top: 5px;
        }

        @media(max-width: 600px) {
            .form-grid {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>

<body>

<div class="container">

    <h1>Loan Approval Prediction</h1>

    <p class="subtitle">
        Gaussian Naive Bayes Machine Learning Model
    </p>

    <form method="POST">

        <h2>Applicant Profile</h2>

        <div class="form-grid">

            <div>
                <label>Person Age</label>
                <input type="number" name="person_age"
                       step="any" min="0" required>
            </div>

            <div>
                <label>Gender (Encoded Value)</label>
                <input type="number" name="person_gender"
                       step="1" required>
            </div>

            <div>
                <label>Education (Encoded Value)</label>
                <input type="number" name="person_education"
                       step="1" required>
            </div>

            <div>
                <label>Employment Experience (Years)</label>
                <input type="number" name="person_emp_exp"
                       step="1" min="0" required>
            </div>

            <div>
                <label>Home Ownership (Encoded Value)</label>
                <input type="number" name="person_home_ownership"
                       step="1" required>
            </div>

            <div>
                <label>Previous Loan Defaults (Encoded Value)</label>
                <input type="number"
                       name="previous_loan_defaults_on_file"
                       step="1" required>
            </div>

        </div>

        <h2>Financial Information</h2>

        <div class="form-grid">

            <div>
                <label>Annual Income</label>
                <input type="number" name="person_income"
                       step="any" min="0" required>
            </div>

            <div>
                <label>Credit Score</label>
                <input type="number" name="credit_score"
                       step="1" required>
            </div>

            <div>
                <label>Credit History Length (Years)</label>
                <input type="number"
                       name="cb_person_cred_hist_length"
                       step="any" min="0" required>
            </div>

        </div>

        <h2>Loan Details</h2>

        <div class="form-grid">

            <div>
                <label>Loan Amount</label>
                <input type="number" name="loan_amnt"
                       step="any" min="0" required>
            </div>

            <div>
                <label>Loan Intent (Encoded Value)</label>
                <input type="number" name="loan_intent"
                       step="1" required>
            </div>

            <div>
                <label>Loan Interest Rate (%)</label>
                <input type="number" name="loan_int_rate"
                       step="any" min="0" required>
            </div>

            <div>
                <label>Loan Percent Income</label>
                <input type="number" name="loan_percent_income"
                       step="any" min="0" required>
            </div>

        </div>

        <button type="submit">Predict Loan Status</button>

    </form>

    {% if prediction is not none %}

    <div class="result">

        <h2>Prediction Result</h2>

        <h3>Predicted Class: {{ prediction }}</h3>

        <p>{{ status_message }}</p>

        {% if probabilities %}

            <div class="probability">
                <strong>Class 0 Probability: {{ probabilities[0] }}%</strong>
                <div class="bar">
                    <div class="fill"
                         style="width: {{ probabilities[0] }}%">
                    </div>
                </div>
            </div>

            <div class="probability">
                <strong>Class 1 Probability: {{ probabilities[1] }}%</strong>
                <div class="bar">
                    <div class="fill"
                         style="width: {{ probabilities[1] }}%">
                    </div>
                </div>
            </div>

        {% endif %}

        <p class="note">
            Class meanings depend on the original dataset target encoding.
        </p>

    </div>

    {% endif %}

    {% if error %}
        <div class="error">{{ error }}</div>
    {% endif %}

</div>

</body>
</html>
"""

# --------------------------------
# Prediction route
# --------------------------------

FIELDS = [
    "person_age",
    "person_gender",
    "person_education",
    "person_income",
    "person_emp_exp",
    "person_home_ownership",
    "loan_amnt",
    "loan_intent",
    "loan_int_rate",
    "loan_percent_income",
    "cb_person_cred_hist_length",
    "credit_score",
    "previous_loan_defaults_on_file"
]


@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None
    probabilities = None
    status_message = ""
    error = None

    if request.method == "POST":

        try:
            row = []

            for name in FIELDS:

                value = request.form.get(name, "").strip()

                if not value:
                    raise ValueError(f"Please enter {name}")

                row.append(float(value))

            # Convert input into 2D NumPy array
            import pandas as pd

            input_data = pd.DataFrame([row], columns=FIELDS)

            # Model prediction
            predicted_class = model.predict(input_data)[0]

            prediction = int(predicted_class)

            # Prediction probabilities
            probability_values = model.predict_proba(input_data)[0]

            probabilities = [
                round(float(p) * 100, 2)
                for p in probability_values
            ]

            status_message = (
                "The model predicted class "
                + str(prediction)
                + "."
            )

        except ValueError as e:
            error = str(e)

        except Exception as e:
            error = "Prediction error: " + str(e)

    return render_template_string(
        HTML,
        prediction=prediction,
        probabilities=probabilities,
        status_message=status_message,
        error=error
    )


# --------------------------------
# Run application
# --------------------------------

if __name__ == "__main__":
    app.run(debug=True)
