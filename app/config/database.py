import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

load_dotenv()

DATABASE_URL = URL.create(
    "mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_SERVER"),
    port=int(os.getenv("DB_PORT", "3306")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(
    DATABASE_URL,
    echo=False,
    pool_pre_ping=True,
    hide_parameters=True,  # keep password hashes out of error logs
)


def connect_database() -> None:
    """Open a connection and verify that the database is reachable."""
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
