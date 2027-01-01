"""Load the red wine dataset and show the basic Lab 9 outputs."""

import csv
from pathlib import Path

try:
    import pandas as pd
except ImportError:  # The assignment's requirements install pandas for the normal run.
    pd = None


DATA_FILE = Path(__file__).parent / "data" / "winequality-red.csv"
TARGET = "quality"


def main():
    if pd is not None:
        data = pd.read_csv(DATA_FILE)
        first, last, shape, columns = data.head(), data.tail(), data.shape, list(data.columns)
    else:
        with DATA_FILE.open(newline="", encoding="utf-8-sig") as source:
            reader = csv.DictReader(source)
            columns = reader.fieldnames
            rows = list(reader)
        first, last, shape = rows[:5], rows[-5:], (len(rows), len(columns))
    print("First five rows:")
    print(first)
    print("\nLast five rows:")
    print(last)
    print("\nDataset shape:", shape)
    print("\nColumns:", columns)
    print("\nTarget column:", TARGET)
    print("Feature columns:", [column for column in columns if column != TARGET])


if __name__ == "__main__":
    main()
