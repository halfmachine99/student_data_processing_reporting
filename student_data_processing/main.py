"""Student and business data processing application."""
from pathlib import Path
import pandas as pd
from data_loader import load_csv
from data_cleaning import clean_data
from collections_ops import collection_summary
from numpy_analysis import numpy_statistics
from pandas_analysis import assign_grades, filter_students, sort_data, frequency_analysis, cross_tabulation, merge_departments
from reports import student_report, sales_report, quality_report

BASE = Path(__file__).parent
DATA = BASE / "data"
OUTPUT = BASE / "output"


def main():
    OUTPUT.mkdir(exist_ok=True)
    students = load_csv(DATA / "students_dirty.csv")
    sales = load_csv(DATA / "sales_dirty.csv")
    departments = load_csv(DATA / "departments.csv")
    if students is None or sales is None or departments is None:
        print("Please check the input CSV files.")
        return

    print("\n--- DATA CLEANING ---")
    print("Student missing values:\n", students.isna().sum())
    students, student_quality = clean_data(students, "student_id", "median", "unknown")
    sales, sales_quality = clean_data(sales, "order_id", "median", "unknown")
    students = assign_grades(students)
    students = merge_departments(students, departments)

    print("\n--- PYTHON COLLECTIONS ---")
    records = students.to_dict("records")
    subjects, department_set, city_set, department_counts = collection_summary(records)
    print("Subjects:", subjects)
    print("Unique departments:", department_set)
    print("Unique cities:", city_set)
    print("Department counts:", department_counts)
    print("CSE and attendance above 75:", len(filter_students(students, department="CSE", attendance_pct=(75.01, 100))))

    print("\n--- NUMPY STATISTICS ---")
    stats = numpy_statistics(students)
    for key in ("shape", "subject_mean", "subject_median", "subject_std", "percentiles"):
        print(key, stats.get(key))
    print("Failing scores:", stats["failing_scores"])

    print("\n--- PANDAS ANALYSIS ---")
    print("Top 5:\n", sort_data(students, "percentage", False).head(5))
    print("Department frequency:\n", frequency_analysis(students, "department"))
    print("Department and gender:\n", cross_tabulation(students, "department", "gender"))
    print("Grouped summary:\n", students.groupby("department")["total"].agg(["count", "mean", "min", "max"]).round(2))

    print("\n--- REPORTS ---")
    print(student_report(students, OUTPUT))
    print(sales_report(sales, OUTPUT))
    print(quality_report(student_quality, sales_quality, OUTPUT))
    students.to_csv(OUTPUT / "cleaned_students.csv", index=False)
    sales.to_csv(OUTPUT / "cleaned_sales.csv", index=False)
    print("All reports saved in the output folder.")


if __name__ == "__main__":
    main()
