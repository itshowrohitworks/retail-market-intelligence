# Retail analytics API routes:
import logging

logger = logging.getLogger(__name__)

from fastapi import APIRouter, HTTPException, Query

from backend.app.services.retail_service import (
    get_dashboard_summary,
    get_sales_records,
    get_sales_forecast,
)

router = APIRouter(
    prefix="/api/retail",
    tags=["Retail Analytics"],
)


@router.get("/summary")
def dashboard_summary():
    try:
        return get_dashboard_summary()
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail="Unable to retrieve dashboard summary. "
                   "Check database connection and table availability.",
        ) from exc


@router.get("/sales")
def historical_sales(
    start_date: str | None = Query(default=None),
    end_date: str | None = Query(default=None),
):
    try:
        return {
            "data": get_sales_records(start_date, end_date)
        }
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail="Unable to retrieve retail sales data.",
        ) from exc


@router.get("/forecast")
def sales_forecast(
    months: int = Query(default=6, ge=1, le=12),
):
    try:
        return {
            "forecast_months": months,
            "model": "Holt-Winters Exponential Smoothing",
            "data": get_sales_forecast(months),
        }

    except ValueError as exc:
        logger.exception("Forecast validation failed")

        raise HTTPException(
            status_code=422,
            detail=str(exc),
        ) from exc

    except Exception as exc:
        logger.exception("Unexpected forecast generation failure")

        raise HTTPException(
            status_code=500,
            detail="Forecast generation failed. Check backend logs.",
        ) from exc