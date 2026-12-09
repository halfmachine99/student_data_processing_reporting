# Student Data Processing & Reporting System

A console-based Python project that cleans student and sales CSV files, performs collection-based processing, NumPy calculations and Pandas analysis, and creates text/CSV reports.

## Requirements
- Python 3.8 or later
- NumPy
- Pandas

## Setup
Open a terminal in this project folder and run:

```bash
python -m venv venv
```

Activate it:
- Windows: `venv\\Scripts\\activate`
- macOS/Linux: `source venv/bin/activate`

Install libraries:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python main.py
```

Run all tests:

```bash
python -m unittest discover -s tests -v
```

## Features
- Loads CSV data into Pandas DataFrames and shows shape, columns, data types and first five rows.
- Handles missing files and empty files without crashing.
- Uses lists, dictionaries, tuples, sets, comprehensions, `sorted()` and `lambda` for collection tasks.
- Reports missing values, removes exact duplicates and duplicate IDs, and handles invalid marks/quantities.
- Fills numeric missing values using mean, median or zero; fills missing text with `Unknown` or can drop affected rows.
- Filters and sorts records, groups data, calculates frequency tables and cross-tabulations.
- Uses NumPy arrays, masking, vectorised calculations, percentiles, normalisation, clipping and ranking.
- Uses Pandas Series/DataFrames, `groupby`, `agg`, `pivot`-style summaries, `merge`, `cut` and monthly sales analysis.
- Generates student, sales and data-quality reports in `output/`.

## Project structure

```text
student_data_processing/
├── main.py                  # Runs the complete pipeline
├── data_loader.py           # CSV loading and DataFrame creation
├── data_cleaning.py         # Missing values, duplicates and validation
├── collections_ops.py       # List, tuple, set and dictionary operations
├── numpy_analysis.py        # NumPy numerical calculations
├── pandas_analysis.py       # Filtering, sorting, grouping and analysis
├── reports.py               # Text and CSV report generation
├── data/
│   ├── students_dirty.csv   # Student data with missing marks, duplicates and invalid marks
│   ├── students_clean.csv   # Clean student sample data
│   ├── sales_dirty.csv      # Sales data with duplicate and invalid quantity
│   ├── sales_clean.csv      # Clean sales sample data
│   ├── departments.csv      # Department details used for merge
│   ├── empty_students.csv   # Empty-data test file
│   ├── single_student.csv   # Single-row edge-case data
│   └── all_identical_students.csv # Duplicate-removal edge case
├── output/                  # Generated reports and cleaned CSV files
├── tests/
│   └── test_main.py         # Automated test cases (34 checks)
├── requirements.txt
├── test_log.txt
└── README.md
```

## Output files
The program creates `student_report.txt`, `sales_report.txt`, `data_quality_report.txt`, cleaned student/sales CSV files, department and grade summaries, revenue summaries and monthly sales data inside `output/`.

## Notes
- Original CSV files are never overwritten. All cleaning is performed on DataFrame copies and exported to `output/`.
- Student pass threshold is 35 marks per subject. Attendance concern threshold is below 75%.
- Numeric missing-value strategy defaults to median. Text values default to `Unknown`.
- Sales revenue is calculated as `quantity * unit_price`.
