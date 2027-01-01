# Lab 9 Report

## Dataset selection

I selected the Red Wine Quality dataset. It contains physicochemical measurements for red wines and a quality score. It is suitable for a small regression exercise because the target `quality` is numeric.

## Input and target

- **Rows and columns:** 1,599 × 12
- **Target:** `quality`
- **Features:** fixed acidity, volatile acidity, citric acid, residual sugar, chlorides, free sulfur dioxide, total sulfur dioxide, density, pH, sulphates, and alcohol.

The local CSV is included in `data/`. `load_dataset.py` loads it with pandas and prints the requested preview and shape. No machine-learning model is trained in this lab.
