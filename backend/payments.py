
from typing import Optional

from backend.auth.subscription import (
    STRIPE_PRICE_ID,
    STRIPE_SECRET_KEY,
    STRIPE_WEBHOOK_SECRET,
)


def stripe_is_configured() -> bool:

    return bool(
        STRIPE_SECRET_KEY
        and
        STRIPE_PRICE_ID
    )


def create_checkout_session(
    email: str,
    success_url: str,
    cancel_url: str,
):
    """
    Stripe integration boundary.

    Real Stripe calls are intentionally isolated
    here so the rest of the application does not
    depend directly on the payment provider.
    """

    if not stripe_is_configured():

        return {

            "configured": False,

            "message":
                "Stripe is not configured.",

            "checkout_url": None,

        }


    try:

        import stripe

    except ImportError as exc:

        raise RuntimeError(
            "Stripe SDK is not installed."
        ) from exc


    stripe.api_key = (
        STRIPE_SECRET_KEY
    )


    session = (
        stripe.checkout.Session.create(

            mode="subscription",

            customer_email=email,

            line_items=[

                {

                    "price":
                        STRIPE_PRICE_ID,

                    "quantity": 1,

                }

            ],

            success_url=success_url,

            cancel_url=cancel_url,

        )
    )


    return {

        "configured": True,

        "checkout_url":
            session.url,

        "session_id":
            session.id,

    }


def verify_webhook(
    payload: bytes,
    signature: str,
):
    """
    Verify and parse a Stripe webhook.

    Returns None when Stripe is not configured.
    """

    if not STRIPE_WEBHOOK_SECRET:

        return None


    try:

        import stripe

    except ImportError as exc:

        raise RuntimeError(
            "Stripe SDK is not installed."
        ) from exc


    return (
        stripe.Webhook.construct_event(

            payload,

            signature,

            STRIPE_WEBHOOK_SECRET,

        )
    )
