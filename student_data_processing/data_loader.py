"""Load CSV files and prepare DataFrames."""
import pandas as pd


def load_csv(path):
    try:
        df = pd.read_csv(path)
        if df.empty:
            print(f"File is empty: {path}")
            return None
        print(f"Loaded: {path} | Shape: {df.shape}")
        print("Columns:", list(df.columns))
        print(df.dtypes)
        print(df.head())
        return df
    except FileNotFoundError:
        print(f"File not found: {path}")
    except pd.errors.EmptyDataError:
        print(f"File is empty: {path}")
    except Exception as error:
        print(f"Could not load {path}: {error}")
    return None


def build_dataframe(records):
    df = pd.DataFrame(records)
    if df.empty:
        print("No data available")
    return df
