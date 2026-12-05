"""Select, filter, and sort rows and columns with Pandas."""
import pandas as pd

students = pd.DataFrame(
    {
        "name": ["Amina", "Rafi", "Nadia", "Hasan", "Mira"],
        "score": [82, 91, 76, 88, 95],
        "hours_practiced": [5, 8, 3, 6, 9],
    }
)

print("Names:")
print(students["name"])

print("\nSelected rows and columns with loc:")
print(students.loc[students["score"] >= 85, ["name", "score"]])

print("\nFirst two rows with iloc:")
print(students.iloc[:2, :])

print("\nSorted by score (highest first):")
print(students.sort_values("score", ascending=False))
