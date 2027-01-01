# Lab 11 — Train a Regression Model

Run `python train_model.py`. It uses the cleaned Lab 10 CSV, keeps `quality` as the target, makes an 80/20 train/test split, trains Linear Regression, and prints MAE, RMSE, and R-squared. It saves `model.pkl` for Lab 12 and `predictions.csv` for the test rows. The code uses scikit-learn when installed; a short pure-Python linear regression fallback is included for environments where the optional package is not available.

The estimates may be imperfect: this is a simple model, the quality labels are limited integer scores, and the dataset is not a guarantee of real-world wine quality.
