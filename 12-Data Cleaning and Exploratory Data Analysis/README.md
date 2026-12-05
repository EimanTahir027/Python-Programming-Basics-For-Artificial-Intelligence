# Section 12: Data Cleaning and Exploratory Data Analysis

Learn how to inspect, clean, and summarize tabular data before using it in an AI or Machine Learning workflow.

## Learning objectives

- Inspect dataset shape, column types, and summary statistics.
- Identify missing values and duplicate records.
- Apply simple, explainable missing-value strategies.
- Detect potential outliers using the interquartile range (IQR) rule.
- Perform a small exploratory data analysis (EDA).

## Files

| File                           | What you will learn                                   |
| ------------------------------ | ----------------------------------------------------- |
| `day12_dataset_inspection.py`  | Dataset shape, data types, and descriptive statistics |
| `day12_missing_values.py`      | Finding and handling missing values                   |
| `day12_duplicates_outliers.py` | Duplicate rows and IQR-based outlier flags            |
| `day12_eda_summary.py`         | Grouped summaries and correlations                    |

## Setup

```bash
python -m pip install -r requirements.txt
```

## Run the examples

```bash
python day12_dataset_inspection.py
python day12_missing_values.py
python day12_duplicates_outliers.py
python day12_eda_summary.py
```

## Practice tasks

1. Add a missing value to a column and compare the inspection output.
2. Try median imputation instead of mean imputation.
3. Change the IQR multiplier and observe which rows are flagged.
4. Add another grouping column to the EDA summary.

## Important notes

- Missing values should be handled according to the meaning of each column and the task. Mean imputation is only a simple teaching example.
- The IQR rule flags possible outliers; it does not prove that a value is an error.
- Always inspect the data and document assumptions before removing or changing records.
