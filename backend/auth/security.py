
"""
Authentication security primitives.

Passwords use PBKDF2-HMAC-SHA256 from Python's standard
library.

JWT handling is implemented directly so this first milestone
does not introduce unnecessary authentication dependencies.
"""


import base64
import hashlib
import hmac
import json
import secrets
import time


from backend.auth.config import (
    ACCESS_TOKEN_EXPIRE_MINUTES,
    JWT_ALGORITHM,
    JWT_SECRET,
)


# ============================================================
# PASSWORD HASHING
# ============================================================

PASSWORD_ITERATIONS = 310000


def hash_password(
    password: str,
) -> str:

    if not password:

        raise ValueError(
            "Password cannot be empty."
        )


    salt = secrets.token_bytes(
        16
    )


    derived = hashlib.pbkdf2_hmac(

        "sha256",

        password.encode(
            "utf-8"
        ),

        salt,

        PASSWORD_ITERATIONS,

    )


    return (

        f"pbkdf2_sha256$"
        f"{PASSWORD_ITERATIONS}$"
        f"{base64.urlsafe_b64encode(salt).decode()}$"
        f"{base64.urlsafe_b64encode(derived).decode()}"

    )


def verify_password(
    password: str,
    encoded: str,
) -> bool:

    try:

        (
            algorithm,
            iterations,
            salt_encoded,
            hash_encoded,
        ) = encoded.split(
            "$"
        )


        if algorithm != "pbkdf2_sha256":

            return False


        salt = (
            base64.urlsafe_b64decode(
                salt_encoded
            )
        )


        expected = (
            base64.urlsafe_b64decode(
                hash_encoded
            )
        )


        actual = hashlib.pbkdf2_hmac(

            "sha256",

            password.encode(
                "utf-8"
            ),

            salt,

            int(iterations),

        )


        return hmac.compare_digest(
            actual,
            expected,
        )


    except Exception:

        return False


# ============================================================
# JWT
# ============================================================

def _base64url(
    data: bytes,
) -> str:

    return (
        base64.urlsafe_b64encode(
            data
        )
        .rstrip(b"=")
        .decode(
            "ascii"
        )
    )


def _json_part(
    value,
) -> str:

    return _base64url(

        json.dumps(
            value,
            separators=(
                ",",
                ":",
            ),
            sort_keys=True,
        ).encode(
            "utf-8"
        )

    )


def create_access_token(
    user_id: int,
) -> str:

    now = int(
        time.time()
    )


    payload = {

        "sub":
            str(user_id),

        "iat":
            now,

        "exp":
            now
            +
            ACCESS_TOKEN_EXPIRE_MINUTES
            *
            60,

    }


    header = {

        "alg":
            JWT_ALGORITHM,

        "typ":
            "JWT",

    }


    header_part = (
        _json_part(header)
    )


    payload_part = (
        _json_part(payload)
    )


    signing_input = (

        header_part
        +
        "."
        +
        payload_part

    )


    signature = hmac.new(

        JWT_SECRET.encode(
            "utf-8"
        ),

        signing_input.encode(
            "ascii"
        ),

        hashlib.sha256,

    ).digest()


    return (

        signing_input
        +
        "."
        +
        _base64url(
            signature
        )

    )


def decode_access_token(
    token: str,
):

    try:

        (
            header_part,
            payload_part,
            signature_part,
        ) = token.split(
            "."
        )


        signing_input = (

            header_part
            +
            "."
            +
            payload_part

        )


        expected_signature = hmac.new(

            JWT_SECRET.encode(
                "utf-8"
            ),

            signing_input.encode(
                "ascii"
            ),

            hashlib.sha256,

        ).digest()


        provided_signature = (
            base64.urlsafe_b64decode(
                signature_part
                +
                "="
                *
                (
                    -len(signature_part)
                    % 4
                )
            )
        )


        if not hmac.compare_digest(

            expected_signature,

            provided_signature,

        ):

            raise ValueError(
                "Invalid token signature."
            )


        payload = json.loads(

            base64.urlsafe_b64decode(

                payload_part
                +
                "="
                *
                (
                    -len(payload_part)
                    % 4
                )

            )

        )


        if (
            int(payload["exp"])
            <
            int(time.time())
        ):

            raise ValueError(
                "Token has expired."
            )


        return payload


    except Exception as exc:

        raise ValueError(
            "Invalid access token."
        ) from exc
