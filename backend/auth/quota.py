
from backend.auth.subscription import (
    get_plan_limit,
)


def get_user_monthly_limit(
    user,
):

    return get_plan_limit(
        bool(
            user.is_premium
        )
    )


def can_calculate(
    user,
    current_usage: int,
):

    limit = (
        get_user_monthly_limit(
            user
        )
    )


    return (
        current_usage
        <
        limit
    )


def quota_status(
    user,
    current_usage: int,
):

    limit = (
        get_user_monthly_limit(
            user
        )
    )


    return {

        "used":
            current_usage,

        "limit":
            limit,

        "remaining":
            max(
                limit
                -
                current_usage,
                0,
            ),

        "is_premium":
            bool(
                user.is_premium
            ),

    }
