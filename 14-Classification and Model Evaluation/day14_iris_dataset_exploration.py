"""Explore the Iris classification dataset included with Scikit-learn."""
from collections import Counter
from sklearn.datasets import load_iris

iris = load_iris()
X, y = iris.data, iris.target

print("Feature names:", iris.feature_names)
print("Target names:", iris.target_names.tolist())
print("Feature matrix shape:", X.shape)
print("Target shape:", y.shape)
print("Class counts:", Counter(y))
print("\nFirst three examples:")
for features, target in zip(X[:3], y[:3]):
    print(dict(zip(iris.feature_names, features)), "->", iris.target_names[target])
