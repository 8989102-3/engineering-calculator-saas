
from backend.auth.security import (
    create_access_token,
    decode_access_token,
    hash_password,
    verify_password,
)


def test_password_hashing():

    password = (
        "correct-password"
    )


    encoded = (
        hash_password(
            password
        )
    )


    assert (
        encoded
        !=
        password
    )


    assert verify_password(

        password,

        encoded,

    )


    assert not verify_password(

        "wrong-password",

        encoded,

    )


def test_access_token():

    token = (
        create_access_token(
            123
        )
    )


    payload = (
        decode_access_token(
            token
        )
    )


    assert (
        payload["sub"]
        ==
        "123"
    )


    assert (
        "exp"
        in
        payload
    )


def test_invalid_access_token():

    try:

        decode_access_token(
            "invalid.token.value"
        )

    except ValueError:

        return


    raise AssertionError(
        "Invalid token was accepted."
    )
