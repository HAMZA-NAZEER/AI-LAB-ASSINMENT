# Lab 12 Report

## Application

The Flask app has one page with a field for each of the 11 wine measurements. On submission, it checks that every field is present and numeric, arranges values using the feature list saved with `model.pkl`, and displays the predicted `quality` score. Invalid input receives a readable error.

## Model and field mapping

`model.pkl` contains the trained Lab 11 Linear Regression model, its ordered feature names, and the target name. The form uses those saved feature names, so the submitted values match the order used during training.

## Tests and limitation

`test_app.py` submits two real dataset rows and one invalid value using Flask's built-in test client. Run it to see the results in `test_results.txt`. Predictions are estimates from a small training dataset and should not be taken as guaranteed scores.
