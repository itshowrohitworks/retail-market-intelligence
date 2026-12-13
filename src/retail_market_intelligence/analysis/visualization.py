# Retail sales visualizations.

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


CHART_DIR = Path("outputs/charts")
CHART_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")


def plot_retail_sales(df: pd.DataFrame) -> None:
    plt.figure(figsize=(14, 6))

    sns.lineplot(
        data=df,
        x="time",
        y="cell_value",
        marker="o",
        linewidth=2,
    )

    plt.title("US Monthly Retail Trade Sales")
    plt.xlabel("Month")
    plt.ylabel("Sales (Census reported units)")
    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "monthly_retail_sales.png",
        dpi=150,
    )
    plt.close()


def plot_year_over_year_growth(df: pd.DataFrame) -> None:
    data = df.sort_values("time").copy()

    data["yoy_growth_pct"] = (
        data["cell_value"].pct_change(periods=12) * 100
    )

    data = data.dropna(subset=["yoy_growth_pct"])

    if data.empty:
        print("Not enough history for year-over-year growth.")
        return

    plt.figure(figsize=(14, 6))

    sns.lineplot(
        data=data,
        x="time",
        y="yoy_growth_pct",
        marker="o",
    )

    plt.axhline(0, linestyle="--", linewidth=1)

    plt.title("US Retail Sales - Year-over-Year Growth")
    plt.xlabel("Month")
    plt.ylabel("Growth (%)")
    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "retail_yoy_growth.png",
        dpi=150,
    )
    plt.close()


def plot_monthly_seasonality(df: pd.DataFrame) -> None:
    data = df.copy()
    data["month"] = data["time"].dt.month

    monthly_average = (
        data.groupby("month")["cell_value"]
        .mean()
        .reset_index()
    )

    plt.figure(figsize=(12, 5))

    sns.barplot(
        data=monthly_average,
        x="month",
        y="cell_value",
    )

    plt.title("Average Retail Sales by Calendar Month")
    plt.xlabel("Month")
    plt.ylabel("Average Sales (Census reported units)")
    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "monthly_seasonality.png",
        dpi=150,
    )
    plt.close()


def generate_visualizations(df: pd.DataFrame) -> None:
    plot_retail_sales(df)
    plot_year_over_year_growth(df)
    plot_monthly_seasonality(df)

    print(f"Charts saved in {CHART_DIR}.")
