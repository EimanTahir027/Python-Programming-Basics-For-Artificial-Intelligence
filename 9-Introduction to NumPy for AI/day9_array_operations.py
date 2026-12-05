"""Demonstrate vectorized arithmetic, aggregation, filtering, and broadcasting."""

import numpy as np


def main() -> None:
    first = np.array([10, 20, 30, 40])
    second = np.array([1, 2, 3, 4])

    print("First array:", first)
    print("Second array:", second)
    print("Addition:", first + second)
    print("Subtraction:", first - second)
    print("Multiplication:", first * second)
    print("Division:", first / second)
    print("Multiply every element by 2:", first * 2)

    temperatures = np.array([18, 22, 25, 29, 31, 16])
    print("\nTemperatures:", temperatures)
    print("Minimum:", temperatures.min())
    print("Maximum:", temperatures.max())
    print("Mean:", temperatures.mean())
    print("Sum:", temperatures.sum())

    # A boolean condition creates a mask that can filter an array.
    warm_days = temperatures[temperatures >= 25]
    print("Temperatures of 25 or higher:", warm_days)

    # Broadcasting adds a single value to every array element.
    daily_adjustment = 2
    adjusted_temperatures = temperatures + daily_adjustment
    print("After adding 2 degrees:", adjusted_temperatures)


if __name__ == "__main__":
    main()
