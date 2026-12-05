# Section 15: End-to-End Machine Learning Project

Bring together the earlier learning sections by building a small, repeatable classification workflow with Scikit-learn.

This project uses the Wine Recognition dataset bundled with Scikit-learn. It demonstrates a complete educational workflow: inspect data, split data, build a preprocessing/model pipeline, evaluate it, save the trained pipeline, and load it for prediction.

## Learning objectives

- Inspect a built-in dataset and identify its features and target.
- Separate training and testing data.
- Build a reusable preprocessing and classification pipeline.
- Evaluate a model on held-out data.
- Persist a trained pipeline and reload it for inference.

## Files

| File                        | What you will learn                                             |
| --------------------------- | --------------------------------------------------------------- |
| `ml_workflow.py`            | Reusable dataset, pipeline, training, and persistence functions |
| `day15_dataset_overview.py` | Inspect the Wine dataset                                        |
| `day15_train_evaluate.py`   | Train, evaluate, and save the model pipeline                    |
| `day15_predict.py`          | Load the saved pipeline and predict a held-out example          |
| `test_ml_workflow.py`       | Basic automated checks for the workflow helpers                 |

## Setup

```bash
python -m pip install -r requirements.txt
```

## Run the project

Run these commands from this directory:

```bash
python day15_dataset_overview.py
python day15_train_evaluate.py
python day15_predict.py
python -m unittest -v
```

The training script saves the fitted pipeline to `artifacts/wine_classifier.joblib`. The `artifacts/` directory is ignored by Git because it contains a generated model file.

## Workflow

1. Load the built-in dataset.
2. Split the data into training and testing subsets.
3. Fit a pipeline containing `StandardScaler` and `LogisticRegression` using only the training data.
4. Evaluate predictions on the held-out test set.
5. Save the complete fitted pipeline.
6. Reload the pipeline and use it to make a prediction.

## Practice tasks

1. Change the split random seed and compare the evaluation metrics.
2. Try another classifier while keeping preprocessing inside the pipeline.
3. Compare a model with and without feature scaling.
4. Add a test that checks the shape of the prediction output.

## Important notes

- The Wine dataset is a small educational dataset, not a production benchmark.
- A saved Scikit-learn model should only be loaded from a trusted source. Joblib files can execute code during deserialization.
- Do not compare models using the test set repeatedly during model tuning. Keep a separate validation strategy for more advanced experiments.
