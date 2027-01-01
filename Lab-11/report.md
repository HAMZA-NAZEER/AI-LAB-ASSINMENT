# Lab 11 Report

## Model

Linear Regression was selected because `quality` is numeric and the lab is an introductory regression task. The data is split into 80% training and 20% testing rows using a fixed random seed so the example can be repeated. The script uses scikit-learn's `LinearRegression` when installed. A small pure-Python linear regression fallback is included so this project can also run without downloading that package.

## Evaluation

- **MAE** is the average absolute difference between predicted and actual scores.
- **RMSE** gives larger mistakes more weight than MAE.
- **R-squared** summarizes how much score variation the model explains on the test split.

The run in this workspace used the fallback model and reported MAE 0.462, RMSE 0.608, and R-squared 0.357. The fitted model is saved as `model.pkl`, and actual and predicted test values are in `predictions.csv`.

## Limitation

Wine quality scores are subjective and the dataset is limited. A simple linear model may miss nonlinear patterns and should not be treated as a professional wine assessment.
