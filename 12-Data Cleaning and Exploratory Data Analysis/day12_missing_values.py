"""Find and handle missing values with explicit, simple strategies."""
import pandas as pd

students = pd.DataFrame(
    {
        "name": ["Amina", "Rafi", "Nadia", "Hasan", "Mira"],
        "hours_practiced": [5.0, None, 4.0, 6.0, None],
        "score": [82, 91, None, 88, 95],
    }
)

print("Original data:")
print(students)
print("\nMissing values per column:")
print(students.isna().sum())

cleaned = students.copy()
cleaned["hours_practiced"] = cleaned["hours_practiced"].fillna(
    cleaned["hours_practiced"].mean()
)
cleaned["score"] = cleaned["score"].fillna(cleaned["score"].median())

print("\nAfter simple numeric imputation:")
print(cleaned)
print("\nRemaining missing values:")
print(cleaned.isna().sum())
