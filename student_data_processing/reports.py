"""Generate text reports and CSV report tables."""
from datetime import date
from pathlib import Path
import pandas as pd
from pandas_analysis import group_summary, frequency_analysis, grade_distribution, monthly_sales


def student_report(df, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(exist_ok=True)
    if df.empty:
        report = "STUDENT PERFORMANCE REPORT\nNo data available\n"
        (output_dir / "student_report.txt").write_text(report, encoding="utf-8")
        return report
    total = len(df)
    department = group_summary(df, "department", {"student_id": "count", "average": "mean"})
    top = df.nlargest(5, "percentage")
    bottom = df.nsmallest(5, "percentage")
    concerns = df[df["attendance_pct"] < 75]
    grades = grade_distribution(df)
    report = [f"STUDENT PERFORMANCE REPORT ({date.today()})", f"Total students analysed: {total}",
              f"Overall average: {df['percentage'].mean():.2f}%",
              f"Highest / Lowest: {df['percentage'].max():.2f}% / {df['percentage'].min():.2f}%",
              f"Pass / Fail: {(df['result'] == 'Pass').sum()} / {(df['result'] == 'Fail').sum()}",
              "\nDEPARTMENT SUMMARY", department.to_string(), "\nTOP 5 STUDENTS", top[["name", "department", "percentage", "grade"]].to_string(index=False),
              "\nBOTTOM 5 STUDENTS", bottom[["name", "department", "percentage", "grade"]].to_string(index=False),
              "\nGRADE DISTRIBUTION", grades.to_string(index=False), "\nATTENDANCE CONCERNS (<75%)",
              concerns[["name", "attendance_pct", "city"]].to_string(index=False) if not concerns.empty else "None",
              "\nINSIGHTS", f"{department['average'].idxmax()} has the highest department average.",
              f"{(df['result'] == 'Fail').mean() * 100:.2f}% of students failed at least one subject."]
    report = "\n".join(report) + "\n"
    (output_dir / "student_report.txt").write_text(report, encoding="utf-8")
    department.to_csv(output_dir / "department_summary.csv")
    grades.to_csv(output_dir / "grade_distribution.csv", index=False)
    return report


def sales_report(df, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(exist_ok=True)
    if df.empty:
        report = "BUSINESS SALES REPORT\nNo data available\n"
    else:
        data = df.copy()
        data["revenue"] = data["quantity"] * data["unit_price"]
        region = data.groupby("region")["revenue"].sum().sort_values(ascending=False)
        category = data.groupby("category")["revenue"].sum().sort_values(ascending=False)
        product = data.groupby("product")["revenue"].sum().sort_values(ascending=False)
        grouped = data.groupby(["region", "category", "product"]).agg(
            total_revenue=("revenue", "sum"), average_quantity=("quantity", "mean"),
            order_count=("order_id", "count")).round(2)
        pivot = pd.pivot_table(data, values="revenue", index="region", columns="category",
                               aggfunc="sum", fill_value=0).round(2)
        month = monthly_sales(data)
        report = (f"BUSINESS SALES REPORT ({date.today()})\nTotal orders: {len(data)}\n"
                  f"Total revenue: {data['revenue'].sum():,.2f}\nAverage order value: {data['revenue'].mean():,.2f}\n\n"
                  f"REVENUE BY REGION\n{region.to_string()}\n\nREVENUE BY CATEGORY\n{category.to_string()}\n\n"
                  f"REGION / CATEGORY / PRODUCT SUMMARY\n{grouped.to_string()}\n\n"
                  f"REVENUE PIVOT TABLE\n{pivot.to_string()}\n\nMONTHLY TREND\n{month.to_string()}\n\n"
                  f"Best product: {product.idxmax()} ({product.max():,.2f})\n"
                  f"Worst product: {product.idxmin()} ({product.min():,.2f})\n")
        region.to_csv(output_dir / "revenue_by_region.csv")
        category.to_csv(output_dir / "revenue_by_category.csv")
        grouped.to_csv(output_dir / "sales_group_summary.csv")
        pivot.to_csv(output_dir / "revenue_pivot_table.csv")
        month.to_csv(output_dir / "monthly_sales.csv")
    (output_dir / "sales_report.txt").write_text(report, encoding="utf-8")
    return report


def quality_report(student_summary, sales_summary, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(exist_ok=True)
    report = ["DATA QUALITY REPORT", "STUDENT DATA", str(student_summary), "SALES DATA", str(sales_summary)]
    result = "\n".join(report) + "\n"
    (output_dir / "data_quality_report.txt").write_text(result, encoding="utf-8")
    return result
