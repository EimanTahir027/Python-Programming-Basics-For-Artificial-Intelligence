"""Inspect the Wine Recognition dataset bundled with Scikit-learn."""
from collections import Counter
from ml_workflow import load_dataset

X, y, feature_names, class_names = load_dataset()
print("Feature matrix shape:", X.shape)
print("Number of features:", len(feature_names))
print("Feature names:", feature_names)
print("Class names:", class_names)
print("Class counts:", Counter(y))
print("\nFirst two feature rows:")
print(X[:2])
