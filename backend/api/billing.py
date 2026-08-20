
from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Request,
)


from backend.payments import (
    create_checkout_session,
    verify_webhook,
)


from backend.auth.subscription import (
    get_plan_limit,
)


router = APIRouter(
    prefix="/api/billing",
    tags=["billing"],
)


# ============================================================
# AUTHENTICATED USER DEPENDENCY
# ============================================================

def current_user_dependency():

    from backend.api.auth import (
        get_current_user,
    )

    return get_current_user


# ============================================================
# PLANS
# ============================================================

@router.get(
    "/plans"
)
def plans():

    return {

        "plans": [

            {

                "id":
                    "free",

                "name":
                    "Free",

                "monthly_calculations":
                    get_plan_limit(
                        False
                    ),

                "price":
                    0,

            },

            {

                "id":
                    "premium",

                "name":
                    "Premium",

                "monthly_calculations":
                    get_plan_limit(
                        True
                    ),

                "price":
                    "configured_at_checkout",

            },

        ]

    }
@router.get(
    "/../pricing"
)
def pricing():
    return plans()

# ============================================================
# CHECKOUT
# ============================================================

@router.post(
    "/checkout"
)
def checkout(
    request: Request,
    current_user=Depends(
        current_user_dependency()
    ),
):

    if current_user.is_premium:

        raise HTTPException(

            status_code=400,

            detail=(
                "User already has "
                "a premium subscription."
            ),

        )


    try:

        result = (
            create_checkout_session(

                email=current_user.email,

                success_url=(
                    str(request.base_url)
                    +
                    "billing/success"
                ),

                cancel_url=(
                    str(request.base_url)
                    +
                    "billing/cancel"
                ),

            )
        )

    except Exception as exc:

        raise HTTPException(

            status_code=500,

            detail=str(exc),

        )


    return result


# ============================================================
# BILLING STATUS
# ============================================================

@router.get(
    "/status"
)
def billing_status(
    current_user=Depends(
        current_user_dependency()
    ),
):

    is_premium = bool(
        current_user.is_premium
    )


    return {

        "email":
            current_user.email,

        "is_premium":
            is_premium,

        "plan": (

            "premium"

            if is_premium

            else

            "free"

        ),

        "subscription_status":

            getattr(

                current_user,

                "subscription_status",

                "free",

            ),

        "monthly_limit":
            get_plan_limit(
                is_premium
            ),

    }


# ============================================================
# STRIPE WEBHOOK
# ============================================================

@router.post(
    "/webhook"
)
async def stripe_webhook(
    request: Request,
):

    payload = (
        await request.body()
    )


    signature = (
        request.headers.get(
            "stripe-signature",
            "",
        )
    )


    try:

        event = verify_webhook(

            payload,

            signature,

        )

    except Exception as exc:

        raise HTTPException(

            status_code=400,

            detail=(
                f"Invalid webhook: {exc}"
            ),

        )


    if event is None:

        return {

            "received":
                True,

            "configured":
                False,

        }


    event_type = event.get(
        "type"
    )


    supported_events = {

        "checkout.session.completed",

        "customer.subscription.updated",

        "customer.subscription.deleted",

    }


    return {

        "received":
            True,

        "event_type":
            event_type,

        "supported":
            event_type
            in
            supported_events,

    }
