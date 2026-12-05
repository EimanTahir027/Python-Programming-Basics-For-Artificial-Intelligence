# Section 10: Pandas for Data Analysis

Learn how to work with structured data using **Pandas**, a widely used Python library for data analysis.

## Learning objectives

- Create and inspect `Series` and `DataFrame` objects.
- Select rows and columns using labels and positions.
- Filter, sort, and group tabular data.
- Read data from and write data to CSV files.
- Calculate simple summaries that are useful when exploring AI datasets.

## Files

| File                            | What you will learn                                      |
| ------------------------------- | -------------------------------------------------------- |
| `day10_dataframe_basics.py`     | Series, DataFrames, shape, columns, and basic inspection |
| `day10_selection_filtering.py`  | Column selection, `loc`, `iloc`, filtering, and sorting  |
| `day10_grouping_aggregation.py` | `groupby`, aggregation, and summary tables               |
| `day10_csv_workflow.py`         | Reading a CSV file and exporting a summary               |
| `sample_sales.csv`              | Small practice dataset used by the CSV example           |

## Setup

From this directory, create and activate a virtual environment if you have not already done so, then run:

```bash
python -m pip install -r requirements.txt
```

## Run the examples

```bash
python day10_dataframe_basics.py
python day10_selection_filtering.py
python day10_grouping_aggregation.py
python day10_csv_workflow.py
```

The CSV workflow writes `sales_summary.csv` in this directory. This generated file is ignored by the local `.gitignore`.

## Practice tasks

1. Add two rows to `sample_sales.csv` and inspect the updated DataFrame.
2. Filter sales with an amount greater than 100.
3. Group the rows by `region` and calculate total sales.
4. Export a summary grouped by product.

## Important note

The included dataset is small and synthetic. It is intended for learning Pandas operations, not for drawing real business conclusions.
