"""Analyze a small student score table using two-dimensional NumPy arrays."""

import numpy as np


def main() -> None:
    student_names = ["Ayesha", "Rahim", "Nadia", "Hasan"]
    subject_names = ["Python", "Mathematics", "Science"]

    # Rows represent students; columns represent subjects.
    scores = np.array(
        [
            [88, 91, 84],
            [76, 82, 79],
            [95, 89, 93],
            [81, 78, 86],
        ]
    )

    student_averages = scores.mean(axis=1)
    subject_averages = scores.mean(axis=0)

    print("Student averages:")
    for name, average in zip(student_names, student_averages):
        print(f"{name}: {average:.2f}")

    print("\nSubject averages:")
    for subject, average in zip(subject_names, subject_averages):
        print(f"{subject}: {average:.2f}")

    best_student_index = int(np.argmax(student_averages))
    print(
        "\nHighest average: "
        f"{student_names[best_student_index]} "
        f"({student_averages[best_student_index]:.2f})"
    )

    high_score_positions = np.argwhere(scores >= 90)
    print("\nScores of 90 or higher:")
    for student_index, subject_index in high_score_positions:
        print(
            f"{student_names[student_index]} - "
            f"{subject_names[subject_index]}: "
            f"{scores[student_index, subject_index]}"
        )


if __name__ == "__main__":
    main()
