# Data quality validation.

import pandas as pd


OBSERVATION_KEYS = [
    "data_type_code",
    "time_slot_id",
    "seasonally_adj",
    "category_code",
    "time",
]


def validate_retail_data(df: pd.DataFrame) -> dict:
    report = {
        "total_rows": len(df),
        "duplicate_observations": int(
            df.duplicated(subset=OBSERVATION_KEYS).sum()
        ),
        "missing_dates": int(df["time"].isna().sum()),
        "missing_values": int(df["cell_value"].isna().sum()),
        "invalid_error_flags": int(
            (~df["error_data"].isin(["yes", "no"])).sum()
        ),
        "invalid_seasonal_flags": int(
            (~df["seasonally_adj"].isin(["yes", "no"])).sum()
        ),
    }

    if report["total_rows"] == 0:
        raise ValueError("Dataset is empty.")

    if report["duplicate_observations"] > 0:
        raise ValueError("Duplicate observations detected.")

    if report["missing_dates"] > 0:
        raise ValueError("Invalid or missing observation dates detected.")

    return report
