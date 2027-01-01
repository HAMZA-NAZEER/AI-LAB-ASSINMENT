# Lab 10 Report

## Exploration

The program checks shape, column names, data types, summary statistics, missing values, and exact duplicate rows. It also plots counts for each wine quality score.

## Cleaning choices

Exact duplicate rows are removed. If a numeric value is missing, that column's median is used. If a text value is missing, that column's most common value is used. The current dataset's columns are numeric, and it has no category text that needs encoding. The cleaned data is saved as `data/winequality_cleaned.csv` for the next labs.

## Target and features

The target remains `quality`; the other 11 measurements remain the features so Labs 9–12 use the same prediction task.
