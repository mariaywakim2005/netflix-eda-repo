import pandas as pd


def fill_missing_country(df):
    df = df.copy()
    df["country"] = df["country"].fillna("Unknown")
    return df

# def fill_missing_country(df):
#     df = df.copy()
#     # BUG: missing countries are not filled
#     return df


def count_by_type(df):
    return df["type"].value_counts()


def add_year_added(df):
    df = df.copy()
    df["year_added"] = pd.to_datetime(
        df["date_added"].str.strip(), errors="coerce"
    ).dt.year
    return df