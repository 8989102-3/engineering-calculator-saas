
"""
Authentication configuration.

Environment variables can override the development defaults.
Production deployments MUST provide a strong JWT secret.
"""


import os


JWT_SECRET = os.getenv(
    "ENGINEERING_CALCULATOR_JWT_SECRET",
    "development-secret-change-in-production",
)


JWT_ALGORITHM = "HS256"


ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv(
        "ENGINEERING_CALCULATOR_TOKEN_MINUTES",
        "60",
    )
)


ANONYMOUS_DAILY_LIMIT = int(
    os.getenv(
        "ENGINEERING_CALCULATOR_ANONYMOUS_LIMIT",
        "10",
    )
)


FREE_MONTHLY_LIMIT = int(
    os.getenv(
        "ENGINEERING_CALCULATOR_FREE_LIMIT",
        "100",
    )
)


PREMIUM_MONTHLY_LIMIT = int(
    os.getenv(
        "ENGINEERING_CALCULATOR_PREMIUM_LIMIT",
        "1000000",
    )
)
