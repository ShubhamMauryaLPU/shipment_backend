import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

load_dotenv()

DATABASE_URL = URL.create(
    "mssql+pyodbc",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_SERVER"),
    port=int(os.getenv("DB_PORT", "1433")),
    database=os.getenv("DB_NAME"),
    query={
        "driver": os.getenv("DB_DRIVER", "ODBC Driver 18 for SQL Server"),
        "Encrypt": "yes",
        "TrustServerCertificate": "no",
        "timeout": os.getenv("DB_CONNECTION_TIMEOUT", "30"),
    }
)

engine = create_engine(
    DATABASE_URL,
    echo=True,
    pool_pre_ping=True
)


def connect_database() -> None:
    """Open a connection and verify that the database is reachable."""
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
