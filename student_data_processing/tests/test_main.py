import sys
import tempfile
import unittest
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from data_cleaning import clean_data, missing_report
from data_loader import load_csv, build_dataframe
from collections_ops import count_frequency, unique_values, sort_records
from numpy_analysis import numpy_statistics
from pandas_analysis import assign_grades, filter_students, sort_data, group_summary, frequency_analysis, grade_distribution, cross_tabulation, merge_departments, monthly_sales
from reports import student_report, sales_report, quality_report

class ProjectTests(unittest.TestCase):
    def setUp(self):
        self.students = pd.DataFrame({
            "student_id": [1, 2, 3], "name": ["A", "B", "C"],
            "department": ["CSE", "ECE", "CSE"], "gender": ["F", "M", "F"],
            "maths": [90, 30, 60], "science": [80, 40, 70], "english": [70, 50, 80],
            "attendance_pct": [90, 70, 80], "city": ["Pune", "Delhi", "Pune"]})
        self.sales = pd.DataFrame({"order_id": [1, 2], "product": ["Pen", "Book"],
            "category": ["Stationery", "Stationery"], "region": ["North", "South"],
            "quantity": [2, 3], "unit_price": [10, 20], "order_date": ["2026-03-01", "2026-04-01"]})

    def test_01_missing_report(self): self.assertEqual(int(missing_report(self.students).sum()), 0)
    def test_02_remove_exact_duplicates(self):
        d, _ = clean_data(pd.concat([self.students, self.students.iloc[[0]]]), "student_id")
        self.assertEqual(len(d), 3)
    def test_03_remove_duplicate_ids(self):
        d, _ = clean_data(pd.concat([self.students, self.students.iloc[[0]].assign(name="Other")]), "student_id")
        self.assertEqual(d.student_id.nunique(), len(d))
    def test_04_fill_missing_numeric(self):
        x = self.students.copy(); x.loc[0, "maths"] = np.nan
        d, _ = clean_data(x, "student_id", "median")
        self.assertFalse(d.maths.isna().any())
    def test_05_mean_strategy(self):
        x = self.students.copy(); x.loc[0, "maths"] = np.nan
        d, _ = clean_data(x, "student_id", "mean")
        self.assertAlmostEqual(d.loc[0, "maths"], 45)
    def test_06_zero_strategy(self):
        x = self.students.copy(); x.loc[0, "maths"] = np.nan
        d, _ = clean_data(x, "student_id", "zero")
        self.assertEqual(d.loc[0, "maths"], 0)
    def test_07_invalid_marks(self):
        x = self.students.copy(); x.loc[0, "maths"] = 105
        d, _ = clean_data(x, "student_id")
        self.assertNotEqual(d.loc[0, "maths"], 105)
    def test_08_invalid_quantity(self):
        x = self.sales.copy(); x.loc[0, "quantity"] = -1
        d, _ = clean_data(x, "order_id")
        self.assertGreaterEqual(d.loc[0, "quantity"], 0)
    def test_09_frequency(self): self.assertEqual(count_frequency(["A", "B", "A"]), {"A": 2, "B": 1})
    def test_10_unique_set(self): self.assertEqual(unique_values(self.students.to_dict("records"), "department"), {"CSE", "ECE"})
    def test_11_sort_records(self): self.assertEqual(sort_records([{"n": 1}, {"n": 3}], "n", True)[0]["n"], 3)
    def test_12_numpy_shape(self): self.assertEqual(numpy_statistics(self.students)["shape"], (3, 3))
    def test_13_numpy_row_totals(self): np.testing.assert_array_equal(numpy_statistics(self.students)["row_total"], [240, 120, 210])
    def test_14_numpy_fail_mask(self): self.assertEqual(len(numpy_statistics(self.students)["failing_scores"]), 1)
    def test_15_grade_columns(self): self.assertIn("grade", assign_grades(self.students).columns)
    def test_16_grade_boundaries(self):
        x = pd.DataFrame({"maths": [90, 35, 34], "science": [90, 35, 34], "english": [90, 35, 34]})
        self.assertEqual(assign_grades(x)["grade"].astype(str).tolist(), ["A+", "E", "F"])
    def test_17_filter_single(self): self.assertEqual(len(filter_students(self.students, department="CSE")), 2)
    def test_17_filter_range(self): self.assertEqual(len(filter_students(self.students, attendance_pct=(75, 100))), 2)
    def test_18_sort_dataframe(self): self.assertEqual(sort_data(self.students, "maths", False).iloc[0].maths, 90)
    def test_19_group_summary(self): self.assertEqual(len(group_summary(self.students, "department", {"student_id": "count"})), 2)
    def test_20_frequency_percent(self): self.assertAlmostEqual(frequency_analysis(self.students, "department")["percent"].sum(), 100)
    def test_21_grade_distribution(self): self.assertGreater(len(grade_distribution(assign_grades(self.students))), 0)
    def test_22_crosstab(self): self.assertEqual(int(cross_tabulation(self.students, "department", "gender").to_numpy().sum()), 3)
    def test_23_merge(self):
        d = merge_departments(self.students, pd.DataFrame({"department": ["CSE", "ECE"], "hod": ["X", "Y"]}))
        self.assertIn("hod", d.columns)
    def test_24_monthly_sales(self): self.assertEqual(len(monthly_sales(self.sales)), 2)
    def test_25_load_missing_file(self): self.assertIsNone(load_csv(ROOT / "not_here.csv"))
    def test_26_build_dataframe(self): self.assertEqual(len(build_dataframe([{"a": 1}])), 1)
    def test_27_empty_csv(self): self.assertIsNone(load_csv(ROOT / "data" / "empty_students.csv"))
    def test_28_single_row_dataset(self): self.assertEqual(len(pd.read_csv(ROOT / "data" / "single_student.csv")), 1)
    def test_29_all_identical_rows(self):
        d = pd.read_csv(ROOT / "data" / "all_identical_students.csv")
        cleaned, summary = clean_data(d, "student_id")
        self.assertEqual(len(cleaned), 1)
    def test_30_student_report(self):
        with tempfile.TemporaryDirectory() as d:
            result = student_report(assign_grades(self.students), d)
            self.assertIn("STUDENT PERFORMANCE REPORT", result)
            self.assertTrue((Path(d) / "student_report.txt").exists())
    def test_31_sales_report(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertIn("BUSINESS SALES REPORT", sales_report(self.sales, d))
    def test_32_quality_report(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertIn("DATA QUALITY REPORT", quality_report({}, {}, d))
    def test_33_empty_report(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertIn("No data available", student_report(pd.DataFrame(), d))

if __name__ == "__main__":
    unittest.main(verbosity=2)
