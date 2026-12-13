# Main project execution pipeline:

from pathlib import Path

from retail_market_intelligence.data.census import (
    fetch_historical_retail_data,
)
from retail_market_intelligence.processing.cleaning import (
    clean_retail_data,
    select_national_retail_sales,
)
from retail_market_intelligence.processing.validation import (
    validate_retail_data,
)
from retail_market_intelligence.database.connection import (
    get_database_engine,
    test_database_connection,
    save_dataframe,
)
from retail_market_intelligence.analysis.visualization import (
    generate_visualizations,
)
from retail_market_intelligence.analysis.forecasting import (
    forecast_retail_sales,
)


START_YEAR = 2015
END_YEAR = 2025


def main() -> None:
    print("\nRETAIL MARKET INTELLIGENCE:\n")

    # 1. Acquire historical data.
    raw_data = fetch_historical_retail_data(
        start_year=START_YEAR,
        end_year=END_YEAR,
    )

    print("\nRaw dataset shape:", raw_data.shape)

    # 2. Clean data.
    cleaned_data = clean_retail_data(raw_data)

    # 3. Validate data.
    validation_report = validate_retail_data(cleaned_data)

    print("\nDATA VALIDATION:")

    for check, result in validation_report.items():
        print(f"{check}: {result}")

    # 4. Select national retail sales.
    retail_sales = select_national_retail_sales(
        cleaned_data
    )

    print("\nNational sales observations:", len(retail_sales))
    print(
        "Sales coverage:",
        retail_sales["time"].min(),
        "to",
        retail_sales["time"].max(),
    )

    # 5. Save processed data locally.
    Path("data/processed").mkdir(
        parents=True,
        exist_ok=True,
    )

    cleaned_data.to_csv(
        "data/processed/census_retail_observations.csv",
        index=False,
    )

    retail_sales.to_csv(
        "data/processed/national_retail_sales.csv",
        index=False,
    )

    # 6. Store data in PostgreSQL.
    engine = get_database_engine()

    try:
        test_database_connection(engine)

        save_dataframe(
            cleaned_data,
            "census_retail_observations",
            engine,
        )

        save_dataframe(
            retail_sales,
            "national_retail_sales",
            engine,
        )
    finally:
        engine.dispose()

    # 7. Generate visualizations.
    generate_visualizations(retail_sales)

    # 8. Forecast six months.
    forecast = forecast_retail_sales(
        retail_sales,
        forecast_months=6,
    )

    print("\nSIX-MONTH FORECAST:")
    print(forecast.to_string(index=False))

if __name__ == "__main__":
    main()