"""Introduction to NumPy arrays, their properties, and basic indexing."""

import numpy as np


def main() -> None:
    # Create a one-dimensional array.
    numbers = np.array([10, 20, 30, 40, 50])
    print("One-dimensional array:", numbers)
    print("Number of dimensions:", numbers.ndim)
    print("Array shape:", numbers.shape)
    print("Number of elements:", numbers.size)
    print("Data type:", numbers.dtype)

    # Create a two-dimensional array (a matrix).
    scores = np.array([[85, 90, 78], [92, 88, 95]])
    print("\nTwo-dimensional array:\n", scores)
    print("Number of dimensions:", scores.ndim)
    print("Array shape:", scores.shape)

    # Access elements and slices.
    print("\nFirst number:", numbers[0])
    print("Last number:", numbers[-1])
    print("Numbers from index 1 to 3:", numbers[1:4])
    print("First student's scores:", scores[0])
    print("Second student's first score:", scores[1, 0])

    # Reshape six values into two rows and three columns.
    sequence = np.arange(1, 7)
    matrix = sequence.reshape(2, 3)
    print("\nOriginal sequence:", sequence)
    print("Reshaped matrix:\n", matrix)


if __name__ == "__main__":
    main()
