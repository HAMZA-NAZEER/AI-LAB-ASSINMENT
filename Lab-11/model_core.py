"""Small pure-Python fallback for a linear regression model."""

import math


class SimpleLinearRegression:
    """Fit a standardized linear model with batch gradient descent."""

    def __init__(self, steps=1200, learning_rate=0.05):
        self.steps = steps
        self.learning_rate = learning_rate

    def fit(self, x_rows, y_values):
        self.means = [sum(row[i] for row in x_rows) / len(x_rows) for i in range(len(x_rows[0]))]
        self.scales = []
        for index, mean in enumerate(self.means):
            variance = sum((row[index] - mean) ** 2 for row in x_rows) / len(x_rows)
            self.scales.append(math.sqrt(variance) or 1.0)
        standardized = [
            [(value - self.means[i]) / self.scales[i] for i, value in enumerate(row)]
            for row in x_rows
        ]
        self.weights = [sum(y_values) / len(y_values)] + [0.0] * len(self.means)
        for _ in range(self.steps):
            gradients = [0.0] * len(self.weights)
            for row, actual in zip(standardized, y_values):
                estimate = self.weights[0] + sum(w * value for w, value in zip(self.weights[1:], row))
                error = estimate - actual
                gradients[0] += error
                for index, value in enumerate(row, start=1):
                    gradients[index] += error * value
            count = len(y_values)
            self.weights = [
                weight - self.learning_rate * gradient / count
                for weight, gradient in zip(self.weights, gradients)
            ]
        return self

    def predict(self, x_rows):
        results = []
        for row in x_rows:
            scaled = [(value - self.means[i]) / self.scales[i] for i, value in enumerate(row)]
            results.append(self.weights[0] + sum(w * value for w, value in zip(self.weights[1:], scaled)))
        return results
