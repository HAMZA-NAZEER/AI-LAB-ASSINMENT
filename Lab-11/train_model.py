"""Train and save a linear regression model for wine quality."""

import csv
import math
import random
from pathlib import Path

import joblib

from model_core import SimpleLinearRegression


FOLDER = Path(__file__).parent
DATA_FILE = FOLDER / "data" / "winequality_cleaned.csv"
MODEL_FILE = FOLDER / "model.pkl"
TARGET = "quality"


def read_rows():
    with DATA_FILE.open(newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source)
        features = [name for name in reader.fieldnames if name != TARGET]
        rows = [{name: float(row[name]) for name in reader.fieldnames} for row in reader]
    return features, rows


def main():
    features, rows = read_rows()
    random.Random(42).shuffle(rows)
    split = int(len(rows) * 0.80)
    train_rows, test_rows = rows[:split], rows[split:]
    x_train = [[row[name] for name in features] for row in train_rows]
    y_train = [row[TARGET] for row in train_rows]
    x_test = [[row[name] for name in features] for row in test_rows]
    y_test = [row[TARGET] for row in test_rows]

    try:
        from sklearn.linear_model import LinearRegression

        model = LinearRegression()
        model.fit(x_train, y_train)
        model_name = "scikit-learn LinearRegression"
    except ImportError:
        model = SimpleLinearRegression().fit(x_train, y_train)
        model_name = "SimpleLinearRegression fallback (install requirements for scikit-learn)"

    predictions = [float(value) for value in model.predict(x_test)]
    mae = sum(abs(actual - predicted) for actual, predicted in zip(y_test, predictions)) / len(y_test)
    rmse = math.sqrt(
        sum((actual - predicted) ** 2 for actual, predicted in zip(y_test, predictions)) / len(y_test)
    )
    target_mean = sum(y_test) / len(y_test)
    total = sum((actual - target_mean) ** 2 for actual in y_test)
    residual = sum((actual - predicted) ** 2 for actual, predicted in zip(y_test, predictions))
    r2 = 1 - residual / total if total else 0.0

    joblib.dump({"model": model, "features": features, "target": TARGET}, MODEL_FILE)
    with (FOLDER / "predictions.csv").open("w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output)
        writer.writerow(["actual_quality", "predicted_quality"])
        writer.writerows(zip(y_test, predictions))

    print("Model:", model_name)
    print("Training rows:", len(x_train))
    print("Testing rows:", len(x_test))
    print(f"MAE: {mae:.3f}")
    print(f"RMSE: {rmse:.3f}")
    print(f"R-squared: {r2:.3f}")
    print("Saved model:", MODEL_FILE.name)
    print("Saved test predictions: predictions.csv")


if __name__ == "__main__":
    main()
