"""Identify duplicate rows and flag potential outliers using the IQR rule."""
import pandas as pd

measurements = pd.DataFrame(
    {
        "record_id": [1, 2, 3, 3, 4, 5, 6],
        "temperature": [21.0, 22.5, 20.5, 20.5, 23.0, 22.0, 45.0],
    }
)

print("Duplicate row count:", measurements.duplicated().sum())
deduplicated = measurements.drop_duplicates().copy()

q1 = deduplicated["temperature"].quantile(0.25)
q3 = deduplicated["temperature"].quantile(0.75)
iqr = q3 - q1
lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

is_potential_outlier = ~deduplicated["temperature"].between(lower_bound, upper_bound)
deduplicated["potential_outlier"] = is_potential_outlier

print("\nData after removing exact duplicate rows:")
print(deduplicated)
print(f"\nIQR bounds: {lower_bound:.2f} to {upper_bound:.2f}")
print("Potential outliers are flagged, not automatically removed.")
