"""Explore and prepare the red wine data for the next lab."""

import csv
import statistics
from pathlib import Path

try:
    import pandas as pd
except ImportError:  # The assignment's requirements install pandas for the normal run.
    pd = None


FOLDER = Path(__file__).parent
DATA_FILE = FOLDER / "data" / "winequality-red.csv"
CLEAN_FILE = FOLDER / "data" / "winequality_cleaned.csv"
PLOT_FILE = FOLDER / "quality_distribution.svg"


def save_quality_plot(values):
    counts = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1
    scores = sorted(counts)
    chart_width, chart_height = 700, 390
    left, top, plot_width, plot_height = 65, 35, 600, 285
    max_count = max(counts.values()) or 1
    bar_width = plot_width / len(scores)
    bars = []
    for index, score in enumerate(scores):
        count = counts[score]
        height = (count / max_count) * plot_height
        x = left + index * bar_width + 8
        y = top + plot_height - height
        bars.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_width - 16:.1f}" '
            f'height="{height:.1f}" fill="#3977a8" />'
            f'<text x="{x + (bar_width - 16) / 2:.1f}" y="{top + plot_height + 22}" '
            f'text-anchor="middle" font-size="14">{score:g}</text>'
            f'<text x="{x + (bar_width - 16) / 2:.1f}" y="{y - 5:.1f}" '
            f'text-anchor="middle" font-size="12">{count}</text>'
        )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{chart_width}" height="{chart_height}" viewBox="0 0 {chart_width} {chart_height}">
<rect width="100%" height="100%" fill="white" />
<text x="350" y="22" text-anchor="middle" font-family="Arial" font-size="18">Red Wine Quality Counts</text>
<line x1="{left}" y1="{top + plot_height}" x2="{left + plot_width}" y2="{top + plot_height}" stroke="#333" />
<line x1="{left}" y1="{top}" x2="{left}" y2="{top + plot_height}" stroke="#333" />
{''.join(bars)}
<text x="350" y="375" text-anchor="middle" font-family="Arial" font-size="14">Quality score</text>
<text x="18" y="180" text-anchor="middle" transform="rotate(-90 18 180)" font-family="Arial" font-size="14">Number of wines</text>
</svg>'''
    PLOT_FILE.write_text(svg, encoding="utf-8")


def run_with_pandas():
    data = pd.read_csv(DATA_FILE)
    print("Shape:", data.shape)
    print("Columns:", list(data.columns))
    print("\nInformation:")
    data.info()
    print("\nSummary statistics:")
    print(data.describe())
    print("\nMissing values by column:")
    print(data.isnull().sum())
    print("\nDuplicate rows:", int(data.duplicated().sum()))

    before = len(data)
    data = data.drop_duplicates().copy()
    removed_duplicates = before - len(data)
    for column in data.select_dtypes(include="number").columns:
        if data[column].isnull().any():
            data[column] = data[column].fillna(data[column].median())
    for column in data.select_dtypes(include="object").columns:
        if data[column].isnull().any():
            data[column] = data[column].fillna(data[column].mode().iloc[0])
    data.to_csv(CLEAN_FILE, index=False)
    save_quality_plot(data["quality"].tolist())
    return len(data), removed_duplicates


def run_without_pandas():
    with DATA_FILE.open(newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source)
        columns = reader.fieldnames
        rows = []
        for raw in reader:
            row = {}
            for column in columns:
                value = raw[column].strip()
                row[column] = float(value) if value else None
            rows.append(row)

    print("Shape:", (len(rows), len(columns)))
    print("Columns:", columns)
    print("\nInformation:")
    print("All 12 columns are numeric; rows:", len(rows))
    print("\nSummary statistics:")
    for column in columns:
        values = [row[column] for row in rows if row[column] is not None]
        print(f"{column}: count={len(values)}, mean={statistics.mean(values):.3f}, min={min(values):g}, max={max(values):g}")
    print("\nMissing values by column:")
    for column in columns:
        print(f"{column}: {sum(row[column] is None for row in rows)}")

    unique_rows = []
    seen = set()
    for row in rows:
        key = tuple(row[column] for column in columns)
        if key not in seen:
            unique_rows.append(row)
            seen.add(key)
    removed_duplicates = len(rows) - len(unique_rows)
    for column in columns:
        values = [row[column] for row in unique_rows if row[column] is not None]
        median = statistics.median(values) if values else 0
        for row in unique_rows:
            if row[column] is None:
                row[column] = median

    with CLEAN_FILE.open("w", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(output, fieldnames=columns)
        writer.writeheader()
        writer.writerows(unique_rows)
    save_quality_plot([row["quality"] for row in unique_rows])
    return len(unique_rows), removed_duplicates


def main():
    if pd is not None:
        clean_rows, removed = run_with_pandas()
    else:
        clean_rows, removed = run_without_pandas()
    print("\nCleaning steps:")
    print(f"Removed exact duplicate rows: {removed}")
    print("Missing numeric values: filled with each column's median, if any.")
    print("Missing text values: filled with each column's most common value, if any.")
    print("Data types: checked; all dataset columns are numeric.")
    print("Category encoding: not needed because there are no text columns.")
    print("Cleaned shape:", (clean_rows, 12))
    print("Saved:", CLEAN_FILE.name)
    print("Saved plot:", PLOT_FILE.name)


if __name__ == "__main__":
    main()
