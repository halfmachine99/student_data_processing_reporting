"""Clean duplicate, missing and invalid values."""
import pandas as pd


def missing_report(df):
    return df.isna().sum()


def clean_data(df, id_column, num_strategy="median", text_strategy="unknown"):
    data = df.copy()
    before = len(data)
    missing_before = missing_report(data)
    data = data.drop_duplicates().copy()
    id_duplicates = data.duplicated(subset=[id_column], keep="first")
    conflicts = data.loc[id_duplicates, id_column].tolist()
    data = data.drop_duplicates(subset=[id_column], keep="first").copy()

    numeric_columns = data.select_dtypes(include="number").columns
    invalid_values = 0
    for column in numeric_columns:
        if column in ("maths", "science", "english"):
            invalid_values += int(((data[column] < 0) | (data[column] > 100)).sum())
        elif column == "quantity":
            invalid_values += int((data[column] < 0).sum())
    for column in numeric_columns:
        if column in ("maths", "science", "english"):
            data.loc[(data[column] < 0) | (data[column] > 100), column] = pd.NA
        elif column == "quantity":
            data.loc[data[column] < 0, column] = pd.NA

    numeric_filled = 0
    for column in numeric_columns:
        count = int(data[column].isna().sum())
        if count:
            if num_strategy == "mean":
                fill_value = data[column].mean()
            elif num_strategy == "zero":
                fill_value = 0
            else:
                fill_value = data[column].median()
            data[column] = data[column].fillna(fill_value)
            numeric_filled += count

    text_filled = 0
    for column in data.select_dtypes(include="object").columns:
        data[column] = data[column].astype("string").str.strip()
        data[column] = data[column].replace("", pd.NA)
        count = int(data[column].isna().sum())
        if count:
            if text_strategy == "drop":
                data = data.dropna(subset=[column])
            else:
                data[column] = data[column].fillna("Unknown")
                text_filled += count

    summary = {
        "rows_before": before,
        "duplicates_removed": before - len(df.drop_duplicates()),
        "id_conflicts": conflicts,
        "missing_before": missing_before.to_dict(),
        "invalid_values": invalid_values,
        "numeric_filled": numeric_filled,
        "text_filled": text_filled,
        "rows_after": len(data),
        "strategy": num_strategy,
    }
    return data.reset_index(drop=True), summary
