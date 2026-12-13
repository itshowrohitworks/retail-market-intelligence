# Data cleaning and transformation.

import pandas as pd

def clean_retail_data(df: pd.DataFrame) -> pd.DataFrame:
    required_columns = [
        "data_type_code",
        "time_slot_id",
        "seasonally_adj",
        "category_code",
        "cell_value",
        "error_data",
        "time",
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    cleaned = df.copy()

    # Standardize text fields.
    text_columns = [
        "data_type_code",
        "time_slot_id",
        "seasonally_adj",
        "category_code",
        "error_data",
    ]

    for column in text_columns:
        cleaned[column] = (
            cleaned[column].astype("string").str.strip()
        )

    # Convert values and dates.
    cleaned["cell_value"] = pd.to_numeric(
        cleaned["cell_value"],
        errors="coerce",
    )

    cleaned["time"] = pd.to_datetime(
        cleaned["time"],
        format="%Y-%m",
        errors="coerce",
    )

    # Useful date dimensions.
    cleaned["year"] = cleaned["time"].dt.year.astype("Int64")
    cleaned["month"] = cleaned["time"].dt.month.astype("Int64")

    # Standardize boolean-like indicators.
    cleaned["seasonally_adj"] = (
        cleaned["seasonally_adj"].str.lower()
    )

    cleaned["error_data"] = (
        cleaned["error_data"].str.lower()
    )

    return cleaned


def select_national_retail_sales(
    df: pd.DataFrame,
) -> pd.DataFrame:
    sales = df[
        (df["data_type_code"] == "SM")
        & (df["category_code"] == "44000")
        & (df["seasonally_adj"] == "yes")
        & (df["error_data"] == "no")
    ].copy()

    sales = sales.dropna(
        subset=["time", "cell_value"]
    )

    sales = sales.sort_values("time")

    sales = sales.drop_duplicates(
        subset=["time"],
        keep="last",
    )

    if sales.empty:
        raise ValueError(
            "No national retail sales observations found."
        )

    return sales.reset_index(drop=True)
