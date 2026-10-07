import pandas as pd;

def clean_tri_data(df):
    df = df.copy()

    #Standardising index name

    df["index_name"] = (
    df["index_name"]
    .str.strip()
    .str.upper()
)

    # Convert dates
    df["Date"] = pd.to_datetime(
        df["Date"],
        format="%d %b %Y"
    )

    # Convert TRI to numeric
    df["TotalReturnsIndex"] = pd.to_numeric(
        df["TotalReturnsIndex"],
        errors="coerce"
    )

    # NTR may not be available for every index
    if "NTR_Value" in df.columns:
        df["NTR_Value"] = pd.to_numeric(
            df["NTR_Value"],
            errors="coerce"
        )

    # Sort oldest -> newest
    df = (
        df
        .sort_values("Date")
        .reset_index(drop=True)
    )

    return df

def validate_tri_data(df, index_name):
    print(f"\n--- {index_name} ---")

    print("Rows:", len(df))
    print("Start:", df["Date"].min())
    print("End:", df["Date"].max())

    print(
        "Duplicate dates:",
        df["Date"].duplicated().sum()
    )

    print(
        "Missing TRI:",
        df["TotalReturnsIndex"].isna().sum()
    )

    print(
        "Non-positive TRI:",
        (df["TotalReturnsIndex"] <= 0).sum()
    )

    print(
        "Chronological:",
        df["Date"].is_monotonic_increasing
    )