
import uuid


from fastapi.testclient import (
    TestClient,
)


from backend.api.app import (
    app,
)


client = TestClient(
    app
)


TEST_EMAIL = (
    "auth-test-"
    +
    str(uuid.uuid4())
    +
    "@example.com"
)


TEST_PASSWORD = (
    "secure-password-123"
)


def test_register():

    response = client.post(

        "/api/auth/register",

        json={

            "email":
                TEST_EMAIL,

            "password":
                TEST_PASSWORD,

        },

    )


    assert (
        response.status_code
        ==
        200
    )


    data = response.json()


    assert (
        "access_token"
        in
        data
    )


    assert (
        data["token_type"]
        ==
        "bearer"
    )


def test_duplicate_register():

    response = client.post(

        "/api/auth/register",

        json={

            "email":
                TEST_EMAIL,

            "password":
                TEST_PASSWORD,

        },

    )


    assert (
        response.status_code
        ==
        409
    )


def test_login():

    response = client.post(

        "/api/auth/login",

        json={

            "email":
                TEST_EMAIL,

            "password":
                TEST_PASSWORD,

        },

    )


    assert (
        response.status_code
        ==
        200
    )


    assert (
        "access_token"
        in
        response.json()
    )


def test_invalid_login():

    response = client.post(

        "/api/auth/login",

        json={

            "email":
                TEST_EMAIL,

            "password":
                "wrong-password",

        },

    )


    assert (
        response.status_code
        ==
        401
    )


def test_current_user():

    login = client.post(

        "/api/auth/login",

        json={

            "email":
                TEST_EMAIL,

            "password":
                TEST_PASSWORD,

        },

    )


    token = (
        login.json()
        ["access_token"]
    )


    response = client.get(

        "/api/auth/me",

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


    data = response.json()


    assert (
        data["email"]
        ==
        TEST_EMAIL
    )


    assert (
        "usage"
        in
        data
    )


def test_unauthenticated_me():

    response = client.get(
        "/api/auth/me"
    )


    assert (
        response.status_code
        ==
        401
    )


def test_usage_endpoint():

    login = client.post(

        "/api/auth/login",

        json={

            "email":
                TEST_EMAIL,

            "password":
                TEST_PASSWORD,

        },

    )


    token = (
        login.json()
        ["access_token"]
    )


    response = client.get(

        "/api/auth/usage",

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


    data = response.json()


    assert (
        "used"
        in
        data
    )


    assert (
        "limit"
        in
        data
    )


    assert (
        "allowed"
        in
        data
    )


def test_authenticated_calculation():

    login = client.post(

        "/api/auth/login",

        json={

            "email":
                TEST_EMAIL,

            "password":
                TEST_PASSWORD,

        },

    )


    token = (
        login.json()
        ["access_token"]
    )


    response = client.post(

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
        response.status_code
        ==
        200
    )


    assert (
        response.json()
        ["results"]
        ["reynolds_number"]
        ==
        200000
    )
