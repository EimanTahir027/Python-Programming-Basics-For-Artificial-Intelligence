# Section 13: Introduction to Machine Learning with Scikit-learn

Start learning the basic workflow of supervised Machine Learning with **Scikit-learn**.

## Learning objectives

- Understand features (`X`) and a target (`y`).
- Separate data into training and testing subsets.
- Fit a simple regression model.
- Generate predictions for unseen examples.
- Evaluate predictions with common regression metrics.

## Files

| File                              | What you will learn                               |
| --------------------------------- | ------------------------------------------------- |
| `day13_features_and_targets.py`   | Features, target values, and tabular input shapes |
| `day13_train_test_split.py`       | Why and how to split data                         |
| `day13_first_regression_model.py` | Train a Linear Regression model                   |
| `day13_regression_metrics.py`     | MAE, MSE, RMSE, and R-squared                     |

## Setup

```bash
python -m pip install -r requirements.txt
```

## Run the examples

```bash
python day13_features_and_targets.py
python day13_train_test_split.py
python day13_first_regression_model.py
python day13_regression_metrics.py
```

## Practice tasks

1. Change the number of generated samples and compare the metrics.
2. Add a second input feature to the regression example.
3. Change `test_size` and observe how the split changes.
4. Compare the model's prediction with the target value for a test row.

## Important notes

The scripts use generated synthetic data so they can run without downloading a dataset. The examples demonstrate a learning workflow and should not be treated as a production model or as evidence of real-world predictive performance.
