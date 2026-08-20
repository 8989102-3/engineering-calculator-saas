
import os


DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///./engineering_calculator.db",
)


def is_sqlite():

    return DATABASE_URL.startswith(
        "sqlite"
    )


def is_postgresql():

    return (
        DATABASE_URL.startswith(
            "postgresql"
        )
        or
        DATABASE_URL.startswith(
            "postgres"
        )
    )


def get_database_url():

    return DATABASE_URL
