"""A one-page Flask form that predicts red wine quality."""

import math
from pathlib import Path

import joblib
from flask import Flask, request

from model_core import SimpleLinearRegression  # Needed if the saved local fallback is used.


APP_FOLDER = Path(__file__).parent
MODEL_INFO = joblib.load(APP_FOLDER / "model.pkl")
MODEL = MODEL_INFO["model"]
FEATURES = MODEL_INFO["features"]
app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    error = None
    values = {}
    if request.method == "POST":
        try:
            numbers = []
            for feature in FEATURES:
                raw_value = request.form.get(feature, "").strip()
                if raw_value == "":
                    raise ValueError(f"Please enter a value for {feature}.")
                number = float(raw_value)
                if not math.isfinite(number):
                    raise ValueError(f"{feature} must be a finite number.")
                numbers.append(number)
                values[feature] = raw_value
            prediction = round(float(MODEL.predict([numbers])[0]), 2)
        except ValueError as problem:
            error = str(problem)

    fields = "".join(
        f'<label>{feature.replace("_", " ").title()} '
        f'<input type="number" step="any" name="{feature}" '
        f'value="{values.get(feature, "")}" required></label>'
        for feature in FEATURES
    )
    result = f"<p class='result'>Predicted wine quality: {prediction}</p>" if prediction is not None else ""
    message = f"<p class='error'>{error}</p>" if error else ""
    return f"""<!doctype html>
<html><head><meta charset="utf-8"><title>Wine Quality Predictor</title>
<style>body{{font:16px Arial;max-width:900px;margin:35px auto;padding:0 18px;color:#243247}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}}
label{{display:flex;flex-direction:column;gap:5px}}input{{padding:8px;border:1px solid #999;border-radius:5px}}
button{{margin-top:18px;padding:10px 18px;background:#22577a;color:white;border:0;border-radius:5px}}
.error{{color:#b00020}}.result{{font-weight:bold;color:#12613b}}</style></head>
<body><h1>Red Wine Quality Predictor</h1>
<p>Enter all 11 wine measurements. The result is an estimated quality score.</p>
<form method="post"><div class="grid">{fields}</div><button>Predict quality</button></form>
{result}{message}</body></html>"""


if __name__ == "__main__":
    app.run(debug=False)
