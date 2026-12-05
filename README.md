# Python Programming Basics for Artificial Intelligence

A beginner-friendly, hands-on learning repository that takes learners from Python programming fundamentals to practical data analysis and introductory Machine Learning workflows.

This repository is organized into **15 progressive learning sections**. Each section focuses on a set of related concepts and uses practical Python examples, exercises, or small projects to help learners build knowledge step by step.

> **Learning approach:** Understand the concepts, run the examples, experiment with the code, and complete the practice tasks. The goal is to build practical programming skills—not simply copy and paste code.

<p align="center">
  <a href="https://www.python.org/">Python</a> ·
  <a href="https://numpy.org/">NumPy</a> ·
  <a href="https://pandas.pydata.org/">Pandas</a> ·
  <a href="https://matplotlib.org/">Matplotlib</a> ·
  <a href="https://scikit-learn.org/">Scikit-learn</a>
</p>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Learning Objectives](#-learning-objectives)
- [Prerequisites](#-prerequisites)
- [Learning Roadmap](#-learning-roadmap)
  - [Python Programming Foundations](#part-1--python-programming-foundations)
  - [Object-Oriented and Numerical Programming](#part-2--object-oriented-and-numerical-programming)
  - [Data Analysis and Visualization](#part-3--data-analysis-and-visualization)
  - [Introductory Machine Learning](#part-4--introductory-machine-learning)
- [Repository Structure](#-repository-structure)
- [Getting Started](#-getting-started)
- [Installing Section Dependencies](#-installing-section-dependencies)
- [Running the Examples](#-running-the-examples)
- [Recommended Study Workflow](#-recommended-study-workflow)
- [Datasets and Responsible Use](#-datasets-and-responsible-use)
- [Next Steps](#-next-steps)
- [Resources](#-resources)
- [Contributing](#-contributing)
- [License](#-license)
- [Contact](#-contact)

---

## 🎯 Overview

Python is widely used in software development, automation, data analysis, Artificial Intelligence (AI), and Machine Learning (ML). Its readable syntax and extensive ecosystem make it a practical language for learners who want to progress from programming fundamentals to data-driven applications.

This repository provides a structured learning path with **15 sections**, beginning with basic Python syntax and continuing through data structures, file handling, object-oriented programming, numerical computing, data analysis, visualization, and introductory Machine Learning.

The learning path is divided into four parts:

1. **Python Programming Foundations (Sections 1–7):** Learn the core language features and develop problem-solving habits.
2. **Object-Oriented and Numerical Programming (Sections 8–9):** Organize code with classes and work with numerical data using NumPy.
3. **Data Analysis and Visualization (Sections 10–12):** Work with tabular datasets, create charts, and perform exploratory data analysis.
4. **Introductory Machine Learning (Sections 13–15):** Learn regression, classification, model evaluation, and a small end-to-end ML workflow.

The examples are intended for learning and experimentation. They are not presented as production-ready AI systems or as guarantees of real-world model performance.

## 🎓 Learning Objectives

By completing the learning path and practicing the examples, learners should be able to:

- Understand Python syntax, variables, data types, operators, and expressions.
- Use conditional statements, loops, and exception handling to control program execution.
- Write reusable functions and organize code with modules.
- Work with lists, tuples, dictionaries, sets, and strings.
- Read, write, and manage files using Python.
- Write more readable and maintainable Python code.
- Understand classes, objects, methods, inheritance, and encapsulation.
- Create and manipulate NumPy arrays and perform vectorized numerical operations.
- Use Pandas to inspect, filter, group, and summarize tabular data.
- Create common data visualizations with Matplotlib.
- Inspect datasets, identify data-quality issues, and perform basic exploratory data analysis.
- Understand features, targets, training/testing splits, regression, and classification.
- Evaluate introductory ML models using appropriate metrics.
- Follow a small, repeatable Machine Learning workflow, including model persistence and prediction.

## ✅ Prerequisites

No previous Python programming experience is required.

You will need:

- Basic computer literacy and familiarity with using files and folders.
- A computer running Windows, macOS, or Linux.
- An internet connection for downloading Python and required packages.
- Python 3 installed on your computer.
- A code editor such as [Visual Studio Code](https://code.visualstudio.com/).
- A willingness to practice, experiment, and solve problems independently.

Some later sections use third-party libraries. Their dependencies are listed in the relevant section's `requirements.txt` file.

---

## 📚 Learning Roadmap

The repository contains **15 sections**, arranged from foundational Python concepts to introductory Machine Learning.

### Part 1 — Python Programming Foundations

| Section | Folder                                                  | Main topics                                                                           | Learning outcome                                   |
| ------- | ------------------------------------------------------- | ------------------------------------------------------------------------------------- | -------------------------------------------------- |
| 1       | `1-Introduction to Python`                              | Python basics, variables, data types, operators, input/output, comments               | Understand and write basic Python programs         |
| 2       | `2-Control Flow in Python`                              | `if`, `elif`, `else`, `for`, `while`, `break`, `continue`, `pass`, exceptions         | Control program execution and handle common errors |
| 3       | `3-Functions and Modules`                               | Function definitions, parameters, return values, lambda expressions, imports, modules | Build reusable and organized code                  |
| 4       | `4-Data Structures (Lists, Tuples, Dictionaries, Sets)` | Lists, tuples, dictionaries, sets, comprehensions                                     | Store, access, and manipulate collections of data  |
| 5       | `5-Working with Strings`                                | String methods, formatting, text processing, regular expressions                      | Process and validate text using Python             |
| 6       | `6-File Handling`                                       | Reading and writing files, file modes, paths, working with text files                 | Persist and retrieve information from files        |
| 7       | `7-Pythonic Code and Project Work`                      | Readable Python, practical examples, task management project                          | Apply foundational concepts in a small project     |

#### Section 1: Introduction to Python

Start with the fundamentals of Python programming. Learn how Python statements are written and executed, and practice working with variables, built-in data types, operators, input/output, and comments.

**You will practice:**

- Declaring variables and understanding common data types.
- Performing arithmetic and comparison operations.
- Receiving input and displaying output.
- Writing and running simple Python scripts.

#### Section 2: Control Flow in Python

Learn how to make decisions and repeat operations using Python control-flow statements.

**You will practice:**

- Writing conditional branches with `if`, `elif`, and `else`.
- Using `for` and `while` loops.
- Controlling loops with `break`, `continue`, and `pass`.
- Handling exceptions with `try` and `except` where appropriate.

#### Section 3: Functions and Modules

Learn to divide programs into smaller reusable units and organize related functionality.

**You will practice:**

- Defining functions and calling them.
- Working with parameters, arguments, and return values.
- Understanding local and global scope.
- Exploring lambda expressions and importing modules.

#### Section 4: Data Structures (Lists, Tuples, Dictionaries, Sets)

Explore Python's built-in collection types and understand when each is useful.

**You will practice:**

- Creating, accessing, updating, and iterating over lists.
- Understanding tuples and immutable sequences.
- Storing key-value pairs in dictionaries.
- Using sets for unique values and set operations.
- Applying comprehensions to build collections.

#### Section 5: Working with Strings

Learn how to work with text, transform string values, and recognize common text patterns.

**You will practice:**

- Accessing characters and slicing strings.
- Using common string methods and formatting techniques.
- Searching, replacing, and validating text.
- Exploring regular expressions for pattern matching.

#### Section 6: File Handling

Understand how Python interacts with files and how to read or write persistent data.

**You will practice:**

- Opening and closing files safely.
- Reading text from files and writing content to files.
- Understanding common file modes.
- Working with sample text files and basic file operations.

#### Section 7: Pythonic Code and Project Work

Bring together foundational concepts and practice writing clearer, more maintainable Python programs.

**You will practice:**

- Improving readability and organizing code.
- Reusing functions and built-in Python features.
- Working with sample data.
- Exploring a small task manager project that stores task information.

### Part 2 — Object-Oriented and Numerical Programming

| Section | Folder                           | Main topics                                                                         | Learning outcome                                         |
| ------- | -------------------------------- | ----------------------------------------------------------------------------------- | -------------------------------------------------------- |
| 8       | `8-Object-Oriented Programming`  | Classes, objects, constructors, methods, inheritance, encapsulation                 | Organize related data and behavior into reusable objects |
| 9       | `9-Introduction to NumPy for AI` | Arrays, dimensions, indexing, slicing, vectorization, broadcasting, standardization | Work with numerical data efficiently                     |

#### Section 8: Object-Oriented Programming

Learn how to organize related data and behavior using classes and objects. This section introduces core Object-Oriented Programming (OOP) ideas through focused examples and a small library book tracking project.

**You will practice:**

- Defining classes and creating objects.
- Using constructors and instance attributes.
- Working with instance, class, and static methods.
- Reusing behavior through inheritance and method overriding.
- Applying encapsulation conventions and properties for validation.
- Building a small library book tracker.

**Section files:**

| File                      | Topics                                                  |
| ------------------------- | ------------------------------------------------------- |
| `day8_classes_objects.py` | Classes, objects, constructors, and instance attributes |
| `day8_methods.py`         | Instance methods, class methods, and static methods     |
| `day8_inheritance.py`     | Inheritance, `super()`, and method overriding           |
| `day8_encapsulation.py`   | Encapsulation, properties, and validation               |
| `day8_mini_project.py`    | A small library book tracker using a class              |

No third-party packages are required for this section.

#### Section 9: Introduction to NumPy for AI

Explore NumPy, a widely used Python library for numerical computing. Learn how to represent numerical information as arrays and perform operations that are useful in data processing and AI workflows.

**You will practice:**

- Creating one-dimensional and multidimensional arrays.
- Inspecting array shape, dimensions, size, and data types.
- Using indexing, slicing, and reshaping.
- Performing vectorized arithmetic and aggregation.
- Filtering values with comparisons and Boolean masks.
- Understanding basic broadcasting.
- Representing features and targets and applying basic feature standardization.

**Section files:**

| File                       | Topics                                                            |
| -------------------------- | ----------------------------------------------------------------- |
| `day9_numpy_arrays.py`     | Array creation, properties, indexing, slicing, and reshaping      |
| `day9_array_operations.py` | Vectorized calculations, aggregation, filtering, and broadcasting |
| `day9_ai_dataset.py`       | Feature matrices, target arrays, and feature standardization      |
| `day9_score_analysis.py`   | Practical score analysis using two-dimensional arrays             |
| `requirements.txt`         | NumPy dependency                                                  |

**Important:** The AI dataset example demonstrates numerical data representation and basic preprocessing. It does not train or evaluate a Machine Learning model.

### Part 3 — Data Analysis and Visualization

| Section | Folder                                           | Main topics                                                                      | Learning outcome                          |
| ------- | ------------------------------------------------ | -------------------------------------------------------------------------------- | ----------------------------------------- |
| 10      | `10-Pandas for Data Analysis`                    | Series, DataFrames, selection, filtering, grouping, CSV                          | Inspect and summarize structured datasets |
| 11      | `11-Data Visualization with Matplotlib`          | Line, bar, scatter, histogram, subplots, saving figures                          | Communicate patterns through charts       |
| 12      | `12-Data Cleaning and Exploratory Data Analysis` | Dataset inspection, missing values, duplicates, outliers, summaries, correlation | Assess data quality and explore datasets  |

#### Section 10: Pandas for Data Analysis

Learn how to work with structured data using Pandas. This section introduces Series and DataFrames and demonstrates common workflows for selecting, filtering, grouping, and exporting tabular data.

**You will practice:**

- Creating and inspecting `Series` and `DataFrame` objects.
- Selecting rows and columns by labels and positions.
- Filtering and sorting records.
- Grouping data and calculating aggregate summaries.
- Reading data from and writing data to CSV files.

**Section files:**

| File                            | Topics                                                   |
| ------------------------------- | -------------------------------------------------------- |
| `day10_dataframe_basics.py`     | Series, DataFrames, shape, columns, and basic inspection |
| `day10_selection_filtering.py`  | Column selection, `loc`, `iloc`, filtering, and sorting  |
| `day10_grouping_aggregation.py` | `groupby`, aggregation, and summary tables               |
| `day10_csv_workflow.py`         | Reading a CSV file and exporting a summary               |
| `sample_sales.csv`              | Small synthetic practice dataset                         |
| `requirements.txt`              | Pandas dependency                                        |

The CSV example writes a generated `sales_summary.csv` file in the section directory. The section's `.gitignore` excludes this generated output.

#### Section 11: Data Visualization with Matplotlib

Learn to communicate information through charts using Matplotlib. This section covers common chart types, clear chart labelling, figure layouts, and exporting charts as image files.

**You will practice:**

- Creating and labelling line and bar charts.
- Using scatter plots to inspect relationships.
- Using histograms to examine distributions.
- Comparing multiple charts with subplots.
- Adding titles, axis labels, legends, and grids.
- Saving figures to image files.

**Section files:**

| File                              | Topics                            |
| --------------------------------- | --------------------------------- |
| `day11_line_and_bar_charts.py`    | Line and bar charts               |
| `day11_scatter_and_histograms.py` | Relationships and distributions   |
| `day11_subplots.py`               | Multiple charts in one figure     |
| `day11_save_figures.py`           | Saving figures to PNG files       |
| `requirements.txt`                | Matplotlib and NumPy dependencies |

Generated charts are saved in the section's `outputs/` directory. If a graphical window is unavailable, open the generated image files instead.

#### Section 12: Data Cleaning and Exploratory Data Analysis

Learn how to inspect, clean, and summarize tabular data before using it in an AI or Machine Learning workflow. The examples emphasize inspecting the data and understanding assumptions before transforming records.

**You will practice:**

- Inspecting dataset shape, data types, and descriptive statistics.
- Identifying missing values and duplicate records.
- Applying simple missing-value strategies.
- Flagging potential outliers using the interquartile range (IQR) rule.
- Producing grouped summaries and correlation analysis.

**Section files:**

| File                           | Topics                                                |
| ------------------------------ | ----------------------------------------------------- |
| `day12_dataset_inspection.py`  | Dataset shape, data types, and descriptive statistics |
| `day12_missing_values.py`      | Finding and handling missing values                   |
| `day12_duplicates_outliers.py` | Duplicate rows and IQR-based outlier flags            |
| `day12_eda_summary.py`         | Grouped summaries and correlations                    |
| `requirements.txt`             | Pandas and NumPy dependencies                         |

**Data-quality note:** Mean imputation is only a simple teaching example. Missing values should be handled according to the meaning of each column and the task. The IQR rule flags potential outliers; it does not prove that a value is an error.

### Part 4 — Introductory Machine Learning

| Section | Folder                                                  | Main topics                                                                               | Learning outcome                                    |
| ------- | ------------------------------------------------------- | ----------------------------------------------------------------------------------------- | --------------------------------------------------- |
| 13      | `13-Introduction to Machine Learning with Scikit-learn` | Features, targets, train/test split, regression, metrics                                  | Understand a basic supervised regression workflow   |
| 14      | `14-Classification and Model Evaluation`                | Iris dataset, Logistic Regression, pipelines, confusion matrix, classification report     | Train and evaluate a classification model           |
| 15      | `15-End-to-End Machine Learning Project`                | Dataset inspection, preprocessing pipeline, training, evaluation, persistence, prediction | Connect the steps in a small repeatable ML workflow |

#### Section 13: Introduction to Machine Learning with Scikit-learn

Start learning the basic workflow of supervised Machine Learning with Scikit-learn. This section uses generated data so the examples can run without downloading an external dataset.

**You will practice:**

- Understanding features (`X`) and a target (`y`).
- Separating data into training and testing subsets.
- Fitting a Linear Regression model.
- Generating predictions for unseen examples.
- Evaluating predictions with MAE, MSE, RMSE, and R-squared.

**Section files:**

| File                              | Topics                                            |
| --------------------------------- | ------------------------------------------------- |
| `day13_features_and_targets.py`   | Features, target values, and tabular input shapes |
| `day13_train_test_split.py`       | Why and how to split data                         |
| `day13_first_regression_model.py` | Training a Linear Regression model                |
| `day13_regression_metrics.py`     | MAE, MSE, RMSE, and R-squared                     |
| `requirements.txt`                | NumPy and Scikit-learn dependencies               |

The synthetic examples demonstrate a learning workflow. They should not be treated as production models or as evidence of real-world predictive performance.

#### Section 14: Classification and Model Evaluation

Explore a supervised classification workflow using the Iris dataset included with Scikit-learn. Learn how to prepare the data, train a classifier, and interpret multiple evaluation outputs.

**You will practice:**

- Exploring a labelled dataset and its feature names.
- Understanding class labels and class distribution.
- Splitting data while preserving class proportions.
- Building a preprocessing and Logistic Regression pipeline.
- Evaluating predictions with accuracy, a confusion matrix, and a classification report.

**Section files:**

| File                                | Topics                                           |
| ----------------------------------- | ------------------------------------------------ |
| `day14_iris_dataset_exploration.py` | Inspecting the dataset and class distribution    |
| `day14_classification_pipeline.py`  | Training a scaled Logistic Regression classifier |
| `day14_confusion_matrix.py`         | Reading a confusion matrix                       |
| `day14_prediction_examples.py`      | Predicting labels for held-out examples          |
| `requirements.txt`                  | NumPy and Scikit-learn dependencies              |

**Evaluation note:** The Iris dataset is a small educational dataset. Results on it do not guarantee performance on other datasets or real-world tasks. Evaluation should consider class balance, data leakage, and the cost of different types of errors.

#### Section 15: End-to-End Machine Learning Project

Bring together concepts from the earlier sections by building a small, repeatable classification workflow with Scikit-learn. This project uses the Wine Recognition dataset bundled with Scikit-learn.

The workflow demonstrates dataset inspection, train/test splitting, preprocessing, model fitting, evaluation, model persistence, and prediction with a saved pipeline.

**You will practice:**

- Inspecting a built-in dataset and identifying its features and target.
- Separating training and testing data.
- Building a reusable preprocessing and classification pipeline.
- Evaluating a model on held-out data.
- Saving a fitted pipeline and loading it for inference.
- Running basic automated tests for workflow helpers.

**Section files:**

| File                        | Topics                                                          |
| --------------------------- | --------------------------------------------------------------- |
| `ml_workflow.py`            | Reusable dataset, pipeline, training, and persistence functions |
| `day15_dataset_overview.py` | Inspecting the Wine dataset                                     |
| `day15_train_evaluate.py`   | Training, evaluating, and saving the model pipeline             |
| `day15_predict.py`          | Loading the saved pipeline and making a prediction              |
| `test_ml_workflow.py`       | Automated checks for workflow helpers                           |
| `requirements.txt`          | NumPy, Scikit-learn, and Joblib dependencies                    |

The training script saves the fitted pipeline to `artifacts/wine_classifier.joblib`. This generated artifact is excluded from version control by the section's `.gitignore`.

**Security note:** Only load Joblib model files from sources you trust. Deserializing an untrusted Joblib file can execute code.

---

## 📁 Repository Structure

The repository is organized by learning section. Each numbered directory contains the examples and supporting materials for that part of the roadmap.

```text
Python-Programming-Basics-For-Artificial-Intelligence/
│
├── .github/
│   └── workflows/
│
├── 1-Introduction to Python/
│
├── 2-Control Flow in Python/
│
├── 3-Functions and Modules/
│
├── 4-Data Structures (Lists, Tuples, Dictionaries, Sets)/
│
├── 5-Working with Strings/
│   ├── .gitkeep
│   ├── day5_regex.py
│   ├── day5_strings.py
│   ├── exercise1.py
│   └── exercise2.py
│
├── 6-File Handling/
│   ├── .gitkeep
│   ├── day6_ex1.py
│   ├── day6_ex2.py
│   ├── day6_samples.py
│   ├── fruits.txt
│   └── sample.txt
│
├── 7-Pythonic Code and Project Work/
│   ├── .gitkeep
│   ├── day7_samples.py
│   ├── day7_task_manager.py
│   └── tasks.txt
│
├── 8-Object-Oriented Programming/
│   ├── README.md
│   ├── day8_classes_objects.py
│   ├── day8_methods.py
│   ├── day8_inheritance.py
│   ├── day8_encapsulation.py
│   └── day8_mini_project.py
│
├── 9-Introduction to NumPy for AI/
│   ├── README.md
│   ├── requirements.txt
│   ├── day9_numpy_arrays.py
│   ├── day9_array_operations.py
│   ├── day9_ai_dataset.py
│   └── day9_score_analysis.py
│
├── 10-Pandas for Data Analysis/
│   ├── .gitignore
│   ├── README.md
│   ├── requirements.txt
│   ├── sample_sales.csv
│   ├── day10_dataframe_basics.py
│   ├── day10_selection_filtering.py
│   ├── day10_grouping_aggregation.py
│   └── day10_csv_workflow.py
│
├── 11-Data Visualization with Matplotlib/
│   ├── .gitignore
│   ├── README.md
│   ├── requirements.txt
│   ├── day11_line_and_bar_charts.py
│   ├── day11_scatter_and_histograms.py
│   ├── day11_subplots.py
│   └── day11_save_figures.py
│
├── 12-Data Cleaning and Exploratory Data Analysis/
│   ├── README.md
│   ├── requirements.txt
│   ├── day12_dataset_inspection.py
│   ├── day12_missing_values.py
│   ├── day12_duplicates_outliers.py
│   └── day12_eda_summary.py
│
├── 13-Introduction to Machine Learning with Scikit-learn/
│   ├── README.md
│   ├── requirements.txt
│   ├── day13_features_and_targets.py
│   ├── day13_train_test_split.py
│   ├── day13_first_regression_model.py
│   └── day13_regression_metrics.py
│
├── 14-Classification and Model Evaluation/
│   ├── README.md
│   ├── requirements.txt
│   ├── day14_iris_dataset_exploration.py
│   ├── day14_classification_pipeline.py
│   ├── day14_confusion_matrix.py
│   └── day14_prediction_examples.py
│
├── 15-End-to-End Machine Learning Project/
│   ├── .gitignore
│   ├── README.md
│   ├── requirements.txt
│   ├── ml_workflow.py
│   ├── day15_dataset_overview.py
│   ├── day15_train_evaluate.py
│   ├── day15_predict.py
│   └── test_ml_workflow.py
│
├── images/
│
├── .gitignore
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
└── SECURITY.md
```

> The tree above reflects the intended 15-section repository layout. Generated files, such as chart images, CSV summaries, and saved model artifacts, may appear after running examples; they are excluded from version control where the relevant section-level `.gitignore` provides those rules.

---

## 🛠️ Getting Started

Follow these steps to set up the repository locally.

### Step 1: Install Python

Download a current Python 3 release from the official website:

[https://www.python.org/downloads/](https://www.python.org/downloads/)

Verify that Python is available in your terminal:

```bash
python --version
```

Also verify that `pip` is available:

```bash
python -m pip --version
```

On some macOS and Linux systems, use `python3` instead of `python`:

```bash
python3 --version
```

### Step 2: Clone the Repository

```bash
git clone https://github.com/EimanTahir027/Python-Programming-Basics-For-Artificial-Intelligence.git
```

Move into the project directory:

```bash
cd Python-Programming-Basics-For-Artificial-Intelligence
```

### Step 3: Create a Virtual Environment

A virtual environment keeps project packages isolated from other Python projects.

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

**macOS and Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

After activation, you can upgrade `pip`:

```bash
python -m pip install --upgrade pip
```

### Step 4: Open the Project

If Visual Studio Code is installed and the `code` command is available:

```bash
code .
```

You can also open the repository folder directly from Visual Studio Code.

### Step 5: Start with Section 1

Work through the learning sections in order. Sections 1–8 use the Python standard library and do not require the third-party packages introduced in the later sections. Install additional dependencies when you reach a section that needs them.

---

## 📦 Installing Section Dependencies

Sections 1–8 do not require third-party packages. Sections 9–15 provide their own `requirements.txt` files so that learners can install the dependencies needed for a particular topic.

Run the following commands from the **repository root** while your virtual environment is active:

| Section                   | Dependencies                | Install command                                                                                     |
| ------------------------- | --------------------------- | --------------------------------------------------------------------------------------------------- |
| 9. NumPy for AI           | NumPy                       | `python -m pip install -r "9-Introduction to NumPy for AI/requirements.txt"`                        |
| 10. Pandas                | Pandas                      | `python -m pip install -r "10-Pandas for Data Analysis/requirements.txt"`                           |
| 11. Matplotlib            | Matplotlib, NumPy           | `python -m pip install -r "11-Data Visualization with Matplotlib/requirements.txt"`                 |
| 12. Data Cleaning and EDA | Pandas, NumPy               | `python -m pip install -r "12-Data Cleaning and Exploratory Data Analysis/requirements.txt"`        |
| 13. ML Regression         | NumPy, Scikit-learn         | `python -m pip install -r "13-Introduction to Machine Learning with Scikit-learn/requirements.txt"` |
| 14. Classification        | NumPy, Scikit-learn         | `python -m pip install -r "14-Classification and Model Evaluation/requirements.txt"`                |
| 15. End-to-End ML Project | NumPy, Scikit-learn, Joblib | `python -m pip install -r "15-End-to-End Machine Learning Project/requirements.txt"`                |

You can install dependencies section by section as you progress. If you plan to work through several later sections in the same virtual environment, installing each section's requirements when needed is sufficient.

To verify a package installation, for example NumPy:

```bash
python -c "import numpy; print(numpy.__version__)"
```

---

## ▶️ Running the Examples

Run a Python file by passing its path to the interpreter:

```bash
python path/to/example.py
```

For example, run an OOP exercise from the repository root:

```bash
python "8-Object-Oriented Programming/day8_classes_objects.py"
```

Run a NumPy example after installing Section 9's requirements:

```bash
python "9-Introduction to NumPy for AI/day9_numpy_arrays.py"
```

Run a Pandas example after installing Section 10's requirements:

```bash
python "10-Pandas for Data Analysis/day10_dataframe_basics.py"
```

Run a Matplotlib example after installing Section 11's requirements:

```bash
python "11-Data Visualization with Matplotlib/day11_line_and_bar_charts.py"
```

Run a data-cleaning example after installing Section 12's requirements:

```bash
python "12-Data Cleaning and Exploratory Data Analysis/day12_dataset_inspection.py"
```

Run the introductory regression example after installing Section 13's requirements:

```bash
python "13-Introduction to Machine Learning with Scikit-learn/day13_first_regression_model.py"
```

Run a classification example after installing Section 14's requirements:

```bash
python "14-Classification and Model Evaluation/day14_classification_pipeline.py"
```

For the end-to-end project, run the commands from its directory:

```bash
cd "15-End-to-End Machine Learning Project"
python day15_dataset_overview.py
python day15_train_evaluate.py
python day15_predict.py
python -m unittest -v
```

If your system uses `python3`, replace `python` with `python3` in the commands. Run each section's examples after installing that section's dependencies.

---

## 🧭 Recommended Study Workflow

To get the most out of this repository, follow a consistent process:

1. **Follow the roadmap:** Begin with Section 1 and progress in order.
2. **Understand before running:** Read each example and identify what its statements are doing.
3. **Run the code:** Execute examples locally and observe their output.
4. **Experiment:** Change values, inputs, and small parts of the implementation.
5. **Practice independently:** Try the exercises before checking or adapting an example.
6. **Review regularly:** Revisit earlier concepts when a later section depends on them.
7. **Build small projects:** Apply multiple concepts together rather than studying each topic in isolation.
8. **Keep a learning record:** Note what you learned, what confused you, and what you want to practice next.

**Recommended approach:** Focus on understanding and problem-solving. Copying an example can help you get started, but modifying it and explaining how it works are better ways to check your understanding.

---

## 🧪 Datasets and Responsible Use

The later sections use small educational datasets and examples to make the learning process reproducible:

- Section 10 includes a small synthetic sales CSV file for practicing Pandas workflows.
- Section 13 uses generated data for introductory regression examples.
- Section 14 uses the Iris dataset bundled with Scikit-learn.
- Section 15 uses the Wine Recognition dataset bundled with Scikit-learn.

These datasets are intended for education and practice. Their results should not be generalized automatically to real-world applications.

When working with data and models:

- Inspect the data before changing or removing records.
- Document assumptions used for missing-value handling and outlier detection.
- Keep training and evaluation data separate.
- Avoid data leakage by fitting preprocessing steps only on training data.
- Select evaluation metrics that match the task and the cost of different errors.
- Treat model results as evidence about the example dataset, not as a guarantee of future performance.
- Load serialized model files only from trusted sources.

---

## 🚀 Next Steps

After completing the 15 sections, learners can continue exploring more advanced topics, depending on their interests and goals:

| Area                        | Suggested topics                                                                  |
| --------------------------- | --------------------------------------------------------------------------------- |
| Data Analysis               | Advanced Pandas, joins, time-series data, and data validation                     |
| Machine Learning            | Feature engineering, cross-validation, model selection, and hyperparameter tuning |
| Deep Learning               | Neural network fundamentals, PyTorch, and TensorFlow                              |
| Natural Language Processing | Text preprocessing, embeddings, and language models                               |
| Computer Vision             | Image data processing and introductory vision models                              |
| Software Engineering        | Testing, packaging, type hints, project structure, and deployment                 |

These are suggested follow-up areas, not additional completed sections in the current 15-section roadmap.

---

## 📚 Resources

### Official Python Documentation

- [Python Official Website](https://www.python.org/)
- [Python Documentation](https://docs.python.org/3/)
- [The Python Tutorial](https://docs.python.org/3/tutorial/)

### Official Library Documentation

- [NumPy Documentation](https://numpy.org/doc/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Documentation](https://matplotlib.org/stable/)
- [Scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)
- [Joblib Documentation](https://joblib.readthedocs.io/)
- [PyTorch Documentation](https://docs.pytorch.org/)
- [TensorFlow Tutorials](https://www.tensorflow.org/tutorials)

### Books

- _Python Crash Course_ — Eric Matthes
- _Automate the Boring Stuff with Python_ — Al Sweigart
- _Fluent Python_ — Luciano Ramalho
- _Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow_ — Aurélien Géron

### Practice and Learning Platforms

- [Kaggle](https://www.kaggle.com/) — Datasets, notebooks, and data science practice.
- [Google Colab](https://colab.research.google.com/) — Cloud-hosted Python notebooks.
- [Exercism Python Track](https://exercism.org/tracks/python) — Python practice exercises.

---

## 🤝 Contributing

Contributions are welcome! Improvements to explanations, examples, exercises, documentation, and project organization can make this repository more useful for learners.

Before contributing, please read the repository's [Contributing Guidelines](CONTRIBUTING.md) and [Code of Conduct](CODE_OF_CONDUCT.md).

A typical contribution workflow is:

1. Fork the repository.
2. Clone your fork locally.
3. Create a focused feature branch.
4. Make a clearly scoped change.
5. Run or verify the relevant examples and tests.
6. Commit your changes with a descriptive commit message.
7. Push the branch to your fork.
8. Open a Pull Request explaining the problem, the solution, and the validation performed.

For documentation-only changes, clearly state that no application code was changed and identify any checks that were or were not run.

---

## 📄 License

This project is distributed under the [MIT License](LICENSE).

You may use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the software, subject to the terms and conditions of the license.

---

## 📬 Contact

For questions, suggestions, bug reports, or discussions about the learning materials, please open an issue in the GitHub repository.

Project repository: [EimanTahir027/Python-Programming-Basics-For-Artificial-Intelligence](https://github.com/EimanTahir027/Python-Programming-Basics-For-Artificial-Intelligence)

---

<p align="center">
  <strong>Happy Coding! Keep Learning and Keep Building. 🐍</strong>
</p>
