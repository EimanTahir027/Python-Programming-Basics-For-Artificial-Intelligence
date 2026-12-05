"""Train a first Linear Regression model on generated data."""
import numpy as np
from sklearn.datasets import make_regression
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

X, y = make_regression(
    n_samples=160,
    n_features=2,
    n_informative=2,
    noise=15.0,
    random_state=42,
)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)

print("Learned coefficients:", model.coef_)
print("Intercept:", round(float(model.intercept_), 3))
print("First five predictions:", np.round(predictions[:5], 2))
print("First five actual values:", np.round(y_test[:5], 2))
