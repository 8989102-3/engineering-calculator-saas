
import os


APP_ENV = os.getenv(
    "APP_ENV",
    "development",
)


APP_NAME = os.getenv(
    "APP_NAME",
    "Engineering Calculator SaaS",
)


DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///./engineering_calculator.db",
)


ALLOWED_ORIGINS = [

    origin.strip()

    for origin in os.getenv(
        "ALLOWED_ORIGINS",
        "*",
    ).split(",")

    if origin.strip()

]


RATE_LIMIT_REQUESTS = int(
    os.getenv(
        "RATE_LIMIT_REQUESTS",
        "120",
    )
)


RATE_LIMIT_WINDOW_SECONDS = int(
    os.getenv(
        "RATE_LIMIT_WINDOW_SECONDS",
        "60",
    )
)


LOG_LEVEL = os.getenv(
    "LOG_LEVEL",
    "INFO",
)


TRUSTED_HOSTS = [

    host.strip()

    for host in os.getenv(
        "TRUSTED_HOSTS",
        "",
    ).split(",")

    if host.strip()

]


def is_production() -> bool:

    return (
        APP_ENV.lower()
        ==
        "production"
    )
