import pandas as pd

DATA_PATH = "data/processed/nifty_tri_history.parquet"


def load_data():
    return pd.read_parquet(DATA_PATH)


def test_required_columns():
    df = load_data()
    assert {"index_name", "date", "tri"}.issubset(df.columns)


def test_six_indices():
    df = load_data()
    assert df["index_name"].nunique() == 6


def test_no_duplicates():
    df = load_data()
    assert df.duplicated(["index_name", "date"]).sum() == 0


def test_no_missing_values():
    df = load_data()
    assert df[["index_name", "date", "tri"]].isna().sum().sum() == 0


def test_positive_tri():
    df = load_data()
    assert (df["tri"] > 0).all()


def test_equal_observation_counts():
    df = load_data()
    counts = df.groupby("index_name").size()
    assert counts.nunique() == 1