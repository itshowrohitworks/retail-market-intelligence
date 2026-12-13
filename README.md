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
└── 02_Inspect_Measurement_Code.ipynb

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

## Frontend Application

The project includes an interactive web dashboard built with **React and Vite**. It communicates with the FastAPI backend to retrieve retail sales data, display historical trends, and visualize demand forecasts.

### Frontend Technology Stack

| Technology | Purpose |
|---|---|
| React | Component-based user interface |
| Vite | Frontend development server and build tool |
| JavaScript | Application logic |
| Tailwind CSS | Responsive styling |
| Recharts | Interactive data visualizations |
| Lucide React | Interface icons |
| Fetch API | Communication with FastAPI |

### Dashboard Features

The frontend currently contains four navigable sections:

#### 1. Overview
- Displays key retail sales indicators.
- Shows the latest available reporting period.
- Displays the latest recorded sales value.
- Shows the percentage change from the previous observation.
- Provides a historical sales overview.

#### 2. Sales Analytics
- Displays historical monthly retail sales.
- Visualizes sales trends through interactive charts.
- Presents historical observations in tabular form.

#### 3. Forecasting
- Displays forecasts generated by the backend.
- Uses the Holt-Winters Exponential Smoothing model.
- Supports forecast horizons between 1 and 12 months.
- Visualizes historical and predicted sales values.

#### 4. Data Explorer
- Displays historical retail sales records.
- Provides a tabular view of the data retrieved from the API.

### Frontend Architecture

The frontend follows a component-based structure:

```text
frontend/
├── public/
├── src/
│   ├── components/
│   │   ├── SideBar.jsx
│   │   ├── StatCard.jsx
│   │   ├── SalesChart.jsx
│   │   └── ForecastChart.jsx
│   │
│   ├── services/
│   │   └── api.js
│   │
│   ├── App.jsx
│   ├── index.css
│   └── main.jsx
│
├── index.html
├── package.json
└── vite.config.js
```

**Component responsibilities:**

- `Sidebar.jsx`: Navigation between the dashboard sections.
- `StatCard.jsx`: Reusable KPI cards.
- `SalesChart.jsx`: Historical retail sales visualization.
- `ForecastChart.jsx`: Forecast visualization.
- `api.js`: Centralized API requests to the FastAPI backend.
- `App.jsx`: Main application component, data fetching, state management, and page rendering.
- `index.css`: Global styling and Tailwind CSS integration.

### API Integration

The frontend communicates with the backend running at:

```text
http://127.0.0.1:8000
```

The following endpoints are consumed:

| Endpoint | Method | Purpose |
|---|---|---|
| `/api/retail/summary` | GET | Dashboard summary and KPIs |
| `/api/retail/sales` | GET | Historical retail sales |
| `/api/retail/forecast?months=6` | GET | Sales forecasts |

The frontend retrieves JSON responses from FastAPI and uses React state to render the dashboard dynamically.

### Running the Frontend

**Prerequisites:**
- Node.js and npm
- FastAPI backend configured and running
- PostgreSQL database populated with the required retail sales data

Navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the Vite development server:

```bash
npm run dev
```

Open the application:

```text
http://localhost:5173
```

### Running the Complete Application

The backend and frontend must run simultaneously.

**Terminal 1 — Backend**

From the project root:

```bash
uv run uvicorn backend.app.main:app --reload
```

Backend API:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

**Terminal 2 — Frontend**

```bash
cd frontend
npm run dev
```

Frontend application:

```text
http://localhost:5173
```

### CORS Configuration

The FastAPI application allows requests from the local Vite development server:

```python
allow_origins=["http://localhost:5173"]
```

For deployment, update the allowed origins to match the actual frontend domain.

### Current Frontend Limitations

The current frontend is an MVP implementation. Potential improvements include:

- Add responsive mobile navigation.
- Add interactive date-range filters.
- Add industry and retail-category comparisons.
- Add loading indicators and more detailed error states.
- Add forecast confidence or prediction intervals when supported by the forecasting model.
- Add dashboard authentication and authorization.
- Improve accessibility and automated frontend testing.
- Deploy the frontend and backend with production configurations.