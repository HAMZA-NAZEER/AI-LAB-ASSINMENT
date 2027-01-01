# Lab 10 — Explore and Prepare the Data

Run `python explore_and_clean.py`. The program prints dataset details, missing-value counts, duplicate count, and descriptive statistics. It drops exact duplicate rows, fills missing numeric values with the median and missing text values with the mode when needed, then saves `data/winequality_cleaned.csv`. It also saves a bar chart as `quality_distribution.svg`.

The data has no text categories, so category encoding is not needed.
