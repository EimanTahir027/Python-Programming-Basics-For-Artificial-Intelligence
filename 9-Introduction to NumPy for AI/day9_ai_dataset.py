"""Represent and standardize a small numerical dataset with NumPy.

This is a data-preprocessing demonstration, not a trained ML model.
"""

import numpy as np


def main() -> None:
    feature_names = ["size_sqft", "bedrooms", "age_years"]

    # Each row represents one house; each column represents one feature.
    features = np.array(
        [
            [1200, 3, 10],
            [1500, 3, 8],
            [1800, 4, 5],
            [1000, 2, 15],
            [2000, 4, 3],
            [1600, 3, 7],
        ],
        dtype=float,
    )

    # Example target values associated with the rows above.
    target_prices = np.array([180000, 220000, 275000, 150000, 310000, 235000])

    print("Feature names:", feature_names)
    print("Feature matrix shape:", features.shape)
    print("Feature matrix:\n", features)
    print("Target prices:", target_prices)

    # Calculate one mean and standard deviation for each feature column.
    feature_means = features.mean(axis=0)
    feature_stds = features.std(axis=0)

    # Avoid division by zero if a feature has the same value in every row.
    safe_stds = np.where(feature_stds == 0, 1, feature_stds)
    standardized_features = (features - feature_means) / safe_stds

    print("\nMean of each feature:", feature_means)
    print("Standard deviation of each feature:", feature_stds)
    print("Standardized feature matrix:\n", standardized_features)
    print("Standardized column means:", standardized_features.mean(axis=0))

    print(
        "\nNote: This example prepares numerical data. "
        "It does not fit or evaluate a Machine Learning model."
    )


if __name__ == "__main__":
    main()
