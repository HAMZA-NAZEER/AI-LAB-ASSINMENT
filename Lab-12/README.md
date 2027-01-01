# Lab 12 — Wine Quality Web Form

Run `python app.py`, then open `http://127.0.0.1:5000`. Enter all 11 measurements and select **Predict quality**. The form loads the Lab 11 `model.pkl` file and shows an estimated score. Missing or non-numeric input gives an error message.

Run `python test_app.py` to check two valid examples and one invalid example. `requirements.txt` lists the packages needed to run the app.

The input fields follow the exact feature names and order saved with the model. This keeps the form values aligned with the training columns.
