
"""
Calculation usage metering.
"""


from datetime import (
    date,
)


from backend.auth.config import (
    ANONYMOUS_DAILY_LIMIT,
    FREE_MONTHLY_LIMIT,
    PREMIUM_MONTHLY_LIMIT,
)


class UsageMeter:

    def __init__(self):

        self._anonymous = {}


    def anonymous_key(
        self,
        identifier: str,
    ):

        return (

            str(
                date.today()
            )
            +
            ":"
            +
            identifier

        )


    def anonymous_usage(
        self,
        identifier: str,
    ):

        return self._anonymous.get(

            self.anonymous_key(
                identifier
            ),

            0,

        )


    def check_anonymous(
        self,
        identifier: str,
    ):

        usage = (
            self.anonymous_usage(
                identifier
            )
        )


        return {

            "allowed":
                usage
                <
                ANONYMOUS_DAILY_LIMIT,

            "used":
                usage,

            "limit":
                ANONYMOUS_DAILY_LIMIT,

            "period":
                "daily",

        }


    def consume_anonymous(
        self,
        identifier: str,
    ):

        status = (
            self.check_anonymous(
                identifier
            )
        )


        if not status["allowed"]:

            return status


        key = (
            self.anonymous_key(
                identifier
            )
        )


        self._anonymous[key] = (
            self._anonymous.get(
                key,
                0,
            )
            +
            1
        )


        return (
            self.check_anonymous(
                identifier
            )
        )


    def check_user(
        self,
        user,
    ):

        if user.is_premium:

            limit = (
                PREMIUM_MONTHLY_LIMIT
            )

        else:

            limit = (
                FREE_MONTHLY_LIMIT
            )


        return {

            "allowed":
                user.monthly_calculations
                <
                limit,

            "used":
                user.monthly_calculations,

            "limit":
                limit,

            "period":
                "monthly",

            "premium":
                user.is_premium,

        }


usage_meter = UsageMeter()
