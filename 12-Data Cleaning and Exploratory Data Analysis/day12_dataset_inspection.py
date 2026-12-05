"""Inspect a small dataset before beginning analysis."""
import pandas as pd

records = pd.DataFrame(
    {
        "student": ["Amina", "Rafi", "Nadia", "Hasan", "Mira"],
        "study_hours": [5.0, 7.5, 4.0, 6.0, 8.0],
        "quiz_score": [78, 91, 72, 85, 95],
        "attendance": [0.90, 0.96, 0.84, 0.92, 0.98],
    }
)

print("First rows:")
print(records.head())
print("\nShape:", records.shape)
print("\nData types:")
print(records.dtypes)
print("\nDescriptive statistics:")
print(records.describe(include="all"))
