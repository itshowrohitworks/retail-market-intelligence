# PostgreSQL database connection and storage.

import os

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text


load_dotenv()


def get_database_engine():
    required = [
        "DB_HOST",
        "DB_PORT",
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD",
    ]

    missing = [key for key in required if not os.getenv(key)]

    if missing:
        raise RuntimeError(
            f"Missing database environment variables: {missing}"
        )

    database_url = URL.create(
        drivername="postgresql+psycopg",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")), # type:ignore
        database=os.getenv("DB_NAME"),
    )

    return create_engine(
        database_url,
        pool_pre_ping=True,
    )


def test_database_connection(engine) -> None:
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    print("PostgreSQL connection successful.")


def save_dataframe(
    df: pd.DataFrame,
    table_name: str,
    engine,
) -> None:
    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="replace",
        index=False,
        chunksize=1000,
        method="multi",
    )

    print(
        f"Saved {len(df):,} rows to PostgreSQL table "
        f"'{table_name}'."
    )
