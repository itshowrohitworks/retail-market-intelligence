# Retail sales forecasting:

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing


FORECAST_DIR = Path("outputs/forecasts")
CHART_DIR = Path("outputs/charts")

FORECAST_DIR.mkdir(parents=True, exist_ok=True)
CHART_DIR.mkdir(parents=True, exist_ok=True)


def forecast_retail_sales(
    df: pd.DataFrame,
    forecast_months: int = 6,
) -> pd.DataFrame:
    data = (
        df.sort_values("time")
        .set_index("time")["cell_value"]
        .astype(float)
    )

    data = data.asfreq("MS")

    if data.isna().any():
        raise ValueError(
            "Monthly sales series contains missing months. "
            "Resolve these before forecasting."
        )

    if len(data) < 24:
        raise ValueError(
            "At least 24 monthly observations are required "
            "for seasonal forecasting."
        )

    model = ExponentialSmoothing(
        data,
        trend="add",
        seasonal="add",
        seasonal_periods=12,
        initialization_method="estimated",
    )

    fitted_model = model.fit(optimized=True)

    forecast = fitted_model.forecast(forecast_months)

    forecast_df = forecast.rename(
        "forecast_sales"
    ).reset_index()

    forecast_df.columns = ["time", "forecast_sales"]

    forecast_df.to_csv(
        FORECAST_DIR / "retail_sales_forecast.csv",
        index=False,
    )

    # Plot historical values and future predictions.
    plt.figure(figsize=(14, 6))

    plt.plot(
        data.index,
        data.values, # type:ignore
        label="Historical sales",
    )

    plt.plot(
        forecast.index,
        forecast.values,
        marker="o",
        linestyle="--",
        label="Forecast",
    )

    plt.title("US Retail Sales - Six-Month Forecast")
    plt.xlabel("Month")
    plt.ylabel("Sales (Census reported units)")
    plt.legend()
    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "retail_sales_forecast.png",
        dpi=150,
    )
    plt.close()

    return forecast_df
