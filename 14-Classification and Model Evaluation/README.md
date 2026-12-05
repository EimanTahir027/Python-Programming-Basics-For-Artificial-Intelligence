# Section 14: Classification and Model Evaluation

Explore a supervised classification workflow using the Iris dataset included with Scikit-learn.

## Learning objectives

- Understand classification and class labels.
- Explore a labelled dataset and its feature names.
- Split data while preserving class proportions.
- Build a preprocessing and classification pipeline.
- Evaluate predictions using accuracy, a confusion matrix, and a classification report.

## Files

| File                                | What you will learn                           |
| ----------------------------------- | --------------------------------------------- |
| `day14_iris_dataset_exploration.py` | Inspect the dataset and class distribution    |
| `day14_classification_pipeline.py`  | Train a scaled Logistic Regression classifier |
| `day14_confusion_matrix.py`         | Read a confusion matrix                       |
| `day14_prediction_examples.py`      | Predict labels for held-out examples          |

## Setup

```bash
python -m pip install -r requirements.txt
```

## Run the examples

```bash
python day14_iris_dataset_exploration.py
python day14_classification_pipeline.py
python day14_confusion_matrix.py
python day14_prediction_examples.py
```

## Practice tasks

1. Change the `test_size` while keeping the same `random_state`.
2. Compare the predicted labels with the actual labels.
3. Inspect the confusion matrix to find which classes are confused.
4. Try a different classifier from Scikit-learn and compare its results.

## Important notes

The Iris dataset is a small, well-known educational dataset. Results on it do not guarantee performance on other datasets or real-world tasks. Evaluation should consider class balance, data leakage, and the cost of different error types.
