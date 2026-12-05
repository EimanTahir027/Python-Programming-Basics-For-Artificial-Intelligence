"""Understand feature matrices (X) and target arrays (y)."""
import numpy as np

# Each row represents one example; each column represents one feature.
X = np.array(
    [
        [2.0, 1.0],
        [3.5, 2.0],
        [4.0, 2.5],
        [5.5, 3.0],
    ]
)
# One target value corresponds to each row in X.
y = np.array([55.0, 68.0, 74.0, 89.0])

print("Feature matrix (X):\n", X)
print("X shape:", X.shape)
print("Target array (y):", y)
print("y shape:", y.shape)
print("Number of examples matches:", X.shape[0] == y.shape[0])
