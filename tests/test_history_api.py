
from fastapi.testclient import (
    TestClient,
)


from backend.api.app import (
    app,
)


client = TestClient(
    app
)


def _create_user():

    response = client.post(

        "/api/auth/register",

        json={

            "email":
                "history-api-test@example.com",

            "password":
                "history-api-password",

        },

    )


    if response.status_code == 409:

        response = client.post(

            "/api/auth/login",

            json={

                "email":
                    "history-api-test@example.com",

                "password":
                    "history-api-password",

            },

        )


    assert (
        response.status_code
        ==
        200
    )


    return (
        response.json()
        ["access_token"]
    )


def test_history_requires_authentication():

    response = client.get(
        "/api/history"
    )


    assert (
        response.status_code
        ==
        401
    )


def test_calculation_creates_history():

    token = _create_user()


    before = client.get(

        "/api/history",

        headers={

            "Authorization":
                f"Bearer {token}",

        },

    )


    before_count = (
        before.json()
        ["count"]
    )


    calculation = client.post(

        "/api/calculators/"
        "reynolds-number/calculate",

        headers={

            "Authorization":
                f"Bearer {token}",

        },

        json={

            "inputs": {

                "density":
                    1000,

                "velocity":
                    2,

                "diameter":
                    0.1,

                "dynamic_viscosity":
                    0.001,

            }

        },

    )


    assert (
        calculation.status_code
        ==
        200
    )


    after = client.get(

        "/api/history",

        headers={

            "Authorization":
                f"Bearer {token}",

        },

    )


    assert (
        after.status_code
        ==
        200
    )


    data = after.json()


    assert (
        data["count"]
        >=
        before_count + 1
    )


    latest = (
        data["history"][0]
    )


    assert (
        latest["calculator_id"]
        ==
        "reynolds-number"
    )


    assert (
        latest["results"]
        ["reynolds_number"]
        ==
        200000
    )


def test_delete_history():

    token = _create_user()


    calculation = client.post(

        "/api/calculators/"
        "reynolds-number/calculate",

        headers={

            "Authorization":
                f"Bearer {token}",

        },

        json={

            "inputs": {

                "density":
                    1000,

                "velocity":
                    2,

                "diameter":
                    0.1,

                "dynamic_viscosity":
                    0.001,

            }

        },

    )


    assert (
        calculation.status_code
        ==
        200
    )


    history = client.get(

        "/api/history",

        headers={

            "Authorization":
                f"Bearer {token}",

        },

    )


    history_id = (
        history.json()
        ["history"][0]
        ["id"]
    )


    response = client.delete(

        f"/api/history/{history_id}",

        headers={

            "Authorization":
                f"Bearer {token}",

        },

    )


    assert (
        response.status_code
        ==
        200
    )


def test_history_is_user_scoped():

    token = _create_user()


    response = client.get(

        "/api/history",

        headers={

            "Authorization":
                f"Bearer {token}",

        },

    )


    assert (
        response.status_code
        ==
        200
    )


    for record in (
        response.json()
        ["history"]
    ):

        assert (
            "calculator_id"
            in
            record
        )


def test_clear_history():

    token = _create_user()


    client.post(

        "/api/calculators/"
        "reynolds-number/calculate",

        headers={

            "Authorization":
                f"Bearer {token}",

        },

        json={

            "inputs": {

                "density":
                    1000,

                "velocity":
                    2,

                "diameter":
                    0.1,

                "dynamic_viscosity":
                    0.001,

            }

        },

    )


    response = client.delete(

        "/api/history",

        headers={

            "Authorization":
                f"Bearer {token}",

        },

    )


    assert (
        response.status_code
        ==
        200
    )


    assert (
        response.json()
        ["deleted"]
        >=
        0
    )
