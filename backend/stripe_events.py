
from backend.auth.subscription_service import (
    activate_subscription,
    update_subscription,
    cancel_subscription,
)


def process_subscription_event(
    event,
    user_lookup,
    save_user,
):

    event_type = event.get(
        "type"
    )


    data = (
        event.get(
            "data",
            {}
        )
        or
        {}
    )


    object_data = (
        data.get(
            "object",
            {}
        )
        or
        {}
    )


    if event_type == (
        "checkout.session.completed"
    ):

        email = (
            object_data.get(
                "customer_email"
            )
        )


        customer_id = (
            object_data.get(
                "customer"
            )
        )


        subscription_id = (
            object_data.get(
                "subscription"
            )
        )


        if not email:

            return {
                "processed":
                    False,
                "reason":
                    "missing_customer_email",
            }


        user = user_lookup(
            email
        )


        if user is None:

            return {
                "processed":
                    False,
                "reason":
                    "user_not_found",
            }


        activate_subscription(

            user,

            customer_id=
                customer_id,

            subscription_id=
                subscription_id,

        )


        save_user(
            user
        )


        return {
            "processed":
                True,
            "action":
                "activated",
        }


    if event_type == (
        "customer.subscription.updated"
    ):

        customer_id = (
            object_data.get(
                "customer"
            )
        )


        status = (
            object_data.get(
                "status"
            )
        )


        items = (
            object_data.get(
                "items",
                {}
            )
            or
            {}
        )


        data_items = (
            items.get(
                "data",
                []
            )
            or
            []
        )


        price_id = None


        if data_items:

            first_item = (
                data_items[0]
                or
                {}
            )


            price = (
                first_item.get(
                    "price",
                    {}
                )
                or
                {}
            )


            price_id = (
                price.get(
                    "id"
                )
            )


        user = user_lookup(
            customer_id
        )


        if user is None:

            return {
                "processed":
                    False,
                "reason":
                    "user_not_found",
            }


        update_subscription(

            user,

            status=status,

            price_id=
                price_id,

        )


        save_user(
            user
        )


        return {
            "processed":
                True,
            "action":
                "updated",
        }


    if event_type == (
        "customer.subscription.deleted"
    ):

        customer_id = (
            object_data.get(
                "customer"
            )
        )


        user = user_lookup(
            customer_id
        )


        if user is None:

            return {
                "processed":
                    False,
                "reason":
                    "user_not_found",
            }


        cancel_subscription(
            user
        )


        save_user(
            user
        )


        return {
            "processed":
                True,
            "action":
                "canceled",
        }


    return {
        "processed":
            False,
        "reason":
            "event_not_handled",
        "event_type":
            event_type,
    }
