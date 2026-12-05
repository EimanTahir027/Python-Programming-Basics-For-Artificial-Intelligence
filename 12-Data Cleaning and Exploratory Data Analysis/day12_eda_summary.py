"""Perform a small exploratory analysis with summaries and correlations."""
import pandas as pd

students = pd.DataFrame(
    {
        "group": ["A", "A", "B", "B", "C", "C"],
        "study_hours": [3, 5, 4, 7, 6, 8],
        "practice_questions": [15, 25, 20, 35, 30, 40],
        "score": [62, 74, 68, 86, 81, 93],
    }
)

print("Overall summary:")
print(students.describe())
print("\nAverage metrics by group:")
print(students.groupby("group").mean(numeric_only=True))
print("\nCorrelation matrix:")
print(students.corr(numeric_only=True).round(2))
print("\nReminder: correlations describe association, not necessarily causation.")
