# Section 9: Introduction to NumPy for AI

NumPy is a Python library for numerical computing. Its multidimensional arrays and vectorized operations are widely used in data analysis and as a foundation for many AI and Machine Learning workflows.

This section introduces the NumPy fundamentals needed before moving on to larger data analysis and Machine Learning libraries.

## Learning objectives

By completing this section, you should be able to:

- Import NumPy using the common `np` alias.
- Create and inspect one-dimensional and multidimensional arrays.
- Understand array shape, dimensions, size, and data types.
- Access array elements and slices.
- Perform vectorized arithmetic and aggregation.
- Use comparisons and boolean masks to filter values.
- Understand basic broadcasting.
- Represent a small dataset as a feature matrix and target array.
- Standardize numerical features as a basic preprocessing step.

## Files

| File                       | Topics                                                            |
| -------------------------- | ----------------------------------------------------------------- |
| `day9_numpy_arrays.py`     | Array creation, properties, indexing, slicing, and reshaping      |
| `day9_array_operations.py` | Vectorized calculations, aggregation, filtering, and broadcasting |
| `day9_ai_dataset.py`       | Feature matrices, target arrays, and feature standardization      |
| `day9_score_analysis.py`   | A practical score-analysis example using 2D arrays                |
| `requirements.txt`         | NumPy dependency                                                  |

## Install NumPy

Run this command from the repository root:

```bash
python -m pip install -r "9-Introduction to NumPy for AI/requirements.txt"
```

You can verify the installation with:

```bash
python -c "import numpy; print(numpy.__version__)"
```

## Run the examples

Run commands from the repository root:

```bash
python "9-Introduction to NumPy for AI/day9_numpy_arrays.py"
python "9-Introduction to NumPy for AI/day9_array_operations.py"
python "9-Introduction to NumPy for AI/day9_ai_dataset.py"
python "9-Introduction to NumPy for AI/day9_score_analysis.py"
```

## Important note about the AI dataset example

The dataset example demonstrates how numerical data can be represented and standardized before model training. It does **not** train or evaluate a Machine Learning model.

## Practice

1. Create a NumPy array containing the numbers from 1 to 20.
2. Reshape the array into four rows and five columns.
3. Calculate the minimum, maximum, and mean of the array.
4. Filter all values greater than 10.
5. Create a small dataset with at least two numerical features and calculate the mean of each feature.
