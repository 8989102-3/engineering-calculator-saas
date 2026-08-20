
from datetime import datetime


def activate_subscription(
    user,
    customer_id=None,
    subscription_id=None,
    price_id=None,
):

    user.is_premium = True


    if hasattr(
        user,
        "stripe_customer_id",
    ):

        user.stripe_customer_id = (
            customer_id
        )


    if hasattr(
        user,
        "stripe_subscription_id",
    ):

        user.stripe_subscription_id = (
            subscription_id
        )


    if hasattr(
        user,
        "subscription_price_id",
    ):

        user.subscription_price_id = (
            price_id
        )


    if hasattr(
        user,
        "subscription_status",
    ):

        user.subscription_status = (
            "active"
        )


    if hasattr(
        user,
        "subscription_started_at",
    ):

        user.subscription_started_at = (
            datetime.utcnow()
        )


    return user


def update_subscription(
    user,
    status,
    price_id=None,
):

    if hasattr(
        user,
        "subscription_status",
    ):

        user.subscription_status = (
            status
        )


    if price_id is not None:

        if hasattr(
            user,
            "subscription_price_id",
        ):

            user.subscription_price_id = (
                price_id
            )


    active_states = {

        "active",

        "trialing",

    }


    user.is_premium = (
        status
        in
        active_states
    )


    return user


def cancel_subscription(
    user,
):

    user.is_premium = False


    if hasattr(
        user,
        "subscription_status",
    ):

        user.subscription_status = (
            "canceled"
        )


    return user


def expire_subscription(
    user,
):

    user.is_premium = False


    if hasattr(
        user,
        "subscription_status",
    ):

        user.subscription_status = (
            "expired"
        )


    return user
