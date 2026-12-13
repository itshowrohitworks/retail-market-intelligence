# Retail Market Intelligence & Demand Forecasting

An end-to-end data analytics and time-series forecasting project using real-world monthly retail trade data from the U.S. Census Bureau.

## Project Overview

This project analyzes U.S. retail trade activity using historical monthly observations. It builds a data pipeline to acquire, clean, validate, store and analyze retail market data, followed by a six-month sales forecast.

## Business Objectives

- Analyze monthly national retail sales trends.
- Explore differences across retail industry categories.
- Examine year-over-year retail sales growth.
- Investigate monthly seasonal patterns.
- Build a baseline six-month retail sales forecast.
- Store structured observations in PostgreSQL for querying and analysis.

## Data Source

**U.S. Census Bureau — Monthly Retail Trade and Food Services (MRTS)**

API: https://api.census.gov/data/timeseries/eits/mrts

The initial historical extraction is configured for 2015–2025. Actual coverage depends on the observations returned by the API.

Primary analysis series:

- Measurement: `SM` — Monthly Sales
- Category: `44000` — Retail Trade
- Seasonal adjustment: `yes`
- Error-data indicator: `no`

## Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python 3.12 |
| Data acquisition | Requests, Census API |
| Data processing | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Database | PostgreSQL, SQLAlchemy, Psycopg |
| Forecasting | Statsmodels, Holt-Winters |
| Exploration | JupyterLab |
| Environment | uv |
| Version control | Git, GitHub |

## Pipeline Architecture

1. Retrieve historical observations from the Census API.
2. Clean and standardize the data using Pandas.
3. Validate dates, duplicates and data-quality indicators.
4. Select the national monthly retail sales series.
5. Save processed datasets locally.
6. Store observations in PostgreSQL.
7. Generate sales trend, year-over-year growth and seasonality charts.
8. Generate a six-month Holt-Winters forecast.

## Project Structure

```text
src/retail_market_intelligence/
├── data/
│   └── census.py
├── processing/
│   ├── cleaning.py
│   └── validation.py
├── database/
│   └── connection.py
├── analysis/
│   ├── visualization.py
│   └── forecasting.py
└── main.py

notebooks/
└── 01_census_data_exploration.ipynb

data/processed/
outputs/charts/
outputs/forecasts/
```

## Setup

Clone the repository and install dependencies:

```bash
uv sync
```

Configure a local `.env` file using `.env.example` as a reference. Supply your own Census API key and PostgreSQL credentials.

Create a PostgreSQL database named `retail_market_intelligence`.

Run the complete pipeline:

```bash
uv run python -m retail_market_intelligence.main
```

## Database Tables

The pipeline creates:

- `census_retail_observations`
- `national_retail_sales`

Example query:

```sql
SELECT
    time,
    cell_value
FROM national_retail_sales
ORDER BY time;
```

## Forecasting

The initial forecasting model uses Holt-Winters additive trend and additive seasonality with a 12-month seasonal period.

It generates a six-month forecast. Forecast performance should be evaluated with time-based backtesting before treating predictions as reliable business estimates.

## Outputs

- Cleaned CSV datasets
- PostgreSQL tables
- Monthly retail sales visualization
- Year-over-year growth visualization
- Monthly seasonality visualization
- Six-month forecast chart and CSV

## Current Scope and Future Improvements

The initial version focuses on national retail sales using Census MRTS data.

Planned improvements:

- Add FRED economic indicators.
- Integrate BLS inflation and employment data.
- Develop inflation-adjusted retail sales analysis.
- Add statistical hypothesis testing.
- Compare seasonal-naive, ARIMA and machine-learning forecasting models.
- Implement time-series cross-validation and forecast evaluation.
- Improve database loading with incremental updates and upserts.
- Build an interactive business intelligence dashboard.

## Disclaimer

Forecasts are statistical estimates based on historical observations and should not be interpreted as guaranteed future sales.