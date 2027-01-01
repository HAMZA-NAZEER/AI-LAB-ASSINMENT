"""Check the Flask form with two valid submissions and one invalid submission."""

import csv
from pathlib import Path

from app import app, FEATURES


def main():
    data_file = Path(__file__).parent / "data" / "winequality_cleaned.csv"
    with data_file.open(newline="", encoding="utf-8-sig") as source:
        rows = list(csv.DictReader(source))[:2]
    client = app.test_client()
    results = []

    for number, row in enumerate(rows, start=1):
        response = client.post("/", data={key: str(row[key]) for key in FEATURES})
        passed = response.status_code == 200 and b"Predicted wine quality" in response.data
        results.append(f"Valid submission {number}: {'PASS' if passed else 'FAIL'}")

    bad_form = {key: "1" for key in FEATURES}
    bad_form[FEATURES[0]] = "not-a-number"
    response = client.post("/", data=bad_form)
    passed = response.status_code == 200 and b"could not convert" in response.data
    results.append(f"Invalid submission: {'PASS' if passed else 'FAIL'} (helpful validation message shown)")

    output = "\n".join(results)
    print(output)
    if any("FAIL" in line for line in results):
        raise SystemExit("One or more form checks failed.")


if __name__ == "__main__":
    main()
