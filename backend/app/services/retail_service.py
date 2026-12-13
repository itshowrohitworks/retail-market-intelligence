# Business logic for retail analytics API:

import pandas as pd
from sqlalchemy import text
from statsmodels.tsa.holtwinters import ExponentialSmoothing

from retail_market_intelligence.database.connection import (
    get_database_engine,
)



def get_sales_data(
    start_date: str | None = None,
    end_date: str | None = None,
) -> pd.DataFrame:
    """Retrieve national retail sales from PostgreSQL."""

    query = """
        SELECT time, cell_value
        FROM national_retail_sales
        WHERE 1 = 1
    """

    params = {}

    if start_date is not None:
        query += " AND time >= CAST(:start_date AS DATE)"
        params["start_date"] = start_date

    if end_date is not None:
        query += " AND time <= CAST(:end_date AS DATE)"
        params["end_date"] = end_date

    query += " ORDER BY time"

    engine = get_database_engine()

    try:
        with engine.connect() as connection:
            df = pd.read_sql(
                text(query),
                connection,
                params=params,
            )
    finally:
        engine.dispose()

    if df.empty:
        raise ValueError("No retail sales data found.")

    df["time"] = pd.to_datetime(df["time"])

    df["cell_value"] = pd.to_numeric(
        df["cell_value"],
        errors="coerce",
    )

    return df.dropna(subset=["time", "cell_value"])



def get_dashboard_summary() -> dict:
    df = get_sales_data()

    latest = df.iloc[-1]
    previous = df.iloc[-2] if len(df) >= 2 else None

    monthly_change = None

    if previous is not None and previous["cell_value"] != 0:
        monthly_change = (
            (latest["cell_value"] - previous["cell_value"])
            / abs(previous["cell_value"])
        ) * 100

    return {
        "latest_period": latest["time"].strftime("%Y-%m"),
        "latest_sales": float(latest["cell_value"]),
        "monthly_change_pct": (
            float(monthly_change)
            if monthly_change is not None
            else None
        ),
        "observations": int(len(df)),
        "start_period": df["time"].min().strftime("%Y-%m"),
        "end_period": df["time"].max().strftime("%Y-%m"),
        "unit": "Census reported units",
    }


def get_sales_records(
    start_date: str | None = None,
    end_date: str | None = None,
) -> list[dict]:
    df = get_sales_data(start_date, end_date)

    return [
        {
            "time": row.time.strftime("%Y-%m-%d"), # type:ignore
            "sales": float(row.cell_value), # type:ignore
        }
        for row in df.itertuples(index=False)
    ]


def get_sales_forecast(
    forecast_months: int = 6,
) -> list[dict]:
    if not 1 <= forecast_months <= 12:
        raise ValueError(
            "Forecast horizon must be between 1 and 12 months."
        )

    df = get_sales_data()

    series = (
        df.sort_values("time")
        .set_index("time")["cell_value"]
        .astype(float)
        .asfreq("MS")
    )

    if series.isna().any():
        raise ValueError(
            "Historical series has missing months."
        )

    if len(series) < 24:
        raise ValueError(
            "At least 24 monthly observations are required."
        )

    model = ExponentialSmoothing(
        series,
        trend="add",
        seasonal="add",
        seasonal_periods=12,
        initialization_method="estimated",
    )

    fitted_model = model.fit(optimized=True)
    predictions = fitted_model.forecast(forecast_months)

    return [
        {
            "time": date.strftime("%Y-%m-%d"),
            "forecast_sales": float(value),
        }
        for date, value in predictions.items()
    ]