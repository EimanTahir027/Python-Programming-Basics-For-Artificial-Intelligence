"""Introduction to Pandas Series and DataFrames."""
import pandas as pd

scores = pd.Series([82, 91, 76, 88], name="score")
print("Series:")
print(scores)

students = pd.DataFrame(
    {
        "name": ["Amina", "Rafi", "Nadia", "Hasan"],
        "score": [82, 91, 76, 88],
        "completed": [True, True, False, True],
    }
)

print("\nDataFrame:")
print(students)
print("\nShape:", students.shape)
print("Columns:", students.columns.tolist())
print("\nFirst rows:")
print(students.head(3))
print("\nSummary:")
print(students.describe(include="all"))
