"""Filtering, sorting, grouping and categorical analysis."""
import pandas as pd


def assign_grades(df):
    data = df.copy()
    marks = data[["maths", "science", "english"]]
    data["total"] = marks.sum(axis=1)
    data["average"] = marks.mean(axis=1)
    data["percentage"] = data["average"]
    data["grade"] = pd.cut(data["percentage"], bins=[-1, 35, 50, 60, 70, 80, 90, 101],
                           labels=["F", "E", "D", "C", "B", "A", "A+"], right=False, include_lowest=True)
    data["result"] = marks.ge(35).all(axis=1).map({True: "Pass", False: "Fail"})
    return data


def filter_students(df, **conditions):
    result = df.copy()
    for column, value in conditions.items():
        if column not in result.columns:
            raise KeyError(column)
        if isinstance(value, tuple) and len(value) == 2:
            result = result[result[column].between(value[0], value[1])]
        elif isinstance(value, (list, set, tuple)):
            result = result[result[column].isin(value)]
        else:
            result = result[result[column] == value]
    return result


def sort_data(df, columns, ascending=True):
    return df.sort_values(columns, ascending=ascending).reset_index(drop=True)


def group_summary(df, by, aggregations):
    return df.groupby(by, dropna=False).agg(aggregations).round(2)


def frequency_analysis(df, column):
    counts = df[column].value_counts(dropna=False)
    return pd.DataFrame({"count": counts, "percent": (counts / len(df) * 100).round(2)})


def grade_distribution(df):
    return df["grade"].value_counts().sort_index().rename_axis("grade").reset_index(name="count")


def cross_tabulation(df, first, second):
    return pd.crosstab(df[first], df[second])


def merge_departments(df, departments):
    return df.merge(departments, on="department", how="left")


def monthly_sales(df):
    data = df.copy()
    data["order_date"] = pd.to_datetime(data["order_date"], errors="coerce")
    data["revenue"] = data["quantity"] * data["unit_price"]
    data["month"] = data["order_date"].dt.strftime("%B %Y")
    return data.groupby("month", dropna=False)["revenue"].sum().round(2)


def sales_analysis(df):
    data = df.copy()
    data["revenue"] = data["quantity"] * data["unit_price"]
    return data
