
import os


FREE_MONTHLY_CALCULATIONS = int(
    os.getenv(
        "FREE_MONTHLY_CALCULATIONS",
        "50",
    )
)


PREMIUM_MONTHLY_CALCULATIONS = int(
    os.getenv(
        "PREMIUM_MONTHLY_CALCULATIONS",
        "5000",
    )
)


PREMIUM_PLAN_ID = os.getenv(
    "PREMIUM_PLAN_ID",
    "premium",
)


STRIPE_PRICE_ID = os.getenv(
    "STRIPE_PRICE_ID",
    "",
)


STRIPE_WEBHOOK_SECRET = os.getenv(
    "STRIPE_WEBHOOK_SECRET",
    "",
)


STRIPE_SECRET_KEY = os.getenv(
    "STRIPE_SECRET_KEY",
    "",
)


def get_plan_limit(
    is_premium: bool,
) -> int:

    if is_premium:

        return (
            PREMIUM_MONTHLY_CALCULATIONS
        )

    return (
        FREE_MONTHLY_CALCULATIONS
    )


def plan_name(
    is_premium: bool,
) -> str:

    if is_premium:

        return "premium"

    return "free"
