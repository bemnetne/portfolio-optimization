import pandas as pd


def summarize(df):

    summary = {
        "Rows": len(df),
        "Columns": len(df.columns),
        "Missing Values": df.isnull().sum(),
        "Duplicates": df.duplicated().sum(),
        "Data Types": df.dtypes,
    }

    return summary