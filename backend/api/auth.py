
"""
Authentication API routes.
"""


from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Request,
)


from fastapi.security import (
    HTTPAuthorizationCredentials,
    HTTPBearer,
)


from pydantic import (
    BaseModel,
    Field,
)


from backend.auth.security import (
    create_access_token,
    decode_access_token,
    hash_password,
    verify_password,
)


from backend.auth.users import (
    user_repository,
)


from backend.auth.meter import (
    usage_meter,
)


router = APIRouter(
    prefix="/api/auth",
    tags=["authentication"],
)


bearer = HTTPBearer(
    auto_error=False
)


# ============================================================
# REQUEST MODELS
# ============================================================

class RegisterRequest(
    BaseModel
):

    email: str

    password: str = Field(
        min_length=8
    )


class LoginRequest(
    BaseModel
):

    email: str

    password: str


# ============================================================
# CURRENT USER
# ============================================================

def get_current_user(
    credentials:
        HTTPAuthorizationCredentials
        | None
    =
        Depends(bearer),
):

    if credentials is None:

        raise HTTPException(

            status_code=401,

            detail="Authentication required.",

        )


    try:

        payload = (
            decode_access_token(
                credentials.credentials
            )
        )


        user_id = int(
            payload["sub"]
        )


    except Exception:

        raise HTTPException(

            status_code=401,

            detail="Invalid access token.",

        )


    user = (
        user_repository.get_by_id(
            user_id
        )
    )


    if user is None:

        raise HTTPException(

            status_code=401,

            detail="User no longer exists.",

        )


    return user


# ============================================================
# REGISTER
# ============================================================

@router.post(
    "/register"
)
def register(
    request: RegisterRequest,
):

    email = (
        request.email
        .strip()
        .lower()
    )


    if (
        "@"
        not in
        email
    ):

        raise HTTPException(

            status_code=422,

            detail="Invalid email address.",

        )


    if len(
        request.password
    ) < 8:

        raise HTTPException(

            status_code=422,

            detail=(
                "Password must contain "
                "at least 8 characters."
            ),

        )


    try:

        user = (
            user_repository.create(

                email,

                hash_password(
                    request.password
                ),

            )
        )


    except ValueError as exc:

        raise HTTPException(

            status_code=409,

            detail=str(exc),

        )


    token = (
        create_access_token(
            user.id
        )
    )


    return {

        "access_token":
            token,

        "token_type":
            "bearer",

        "user": {

            "id":
                user.id,

            "email":
                user.email,

            "is_premium":
                user.is_premium,

        },

    }


# ============================================================
# LOGIN
# ============================================================

@router.post(
    "/login"
)
def login(
    request: LoginRequest,
):

    user = (
        user_repository.get_by_email(
            request.email
        )
    )


    if (
        user is None
        or
        not verify_password(

            request.password,

            user.password_hash,

        )
    ):

        raise HTTPException(

            status_code=401,

            detail="Invalid email or password.",

        )


    token = (
        create_access_token(
            user.id
        )
    )


    return {

        "access_token":
            token,

        "token_type":
            "bearer",

        "user": {

            "id":
                user.id,

            "email":
                user.email,

            "is_premium":
                user.is_premium,

        },

    }


# ============================================================
# CURRENT USER
# ============================================================

@router.get(
    "/me"
)
def me(
    user=Depends(
        get_current_user
    ),
):

    usage = (
        usage_meter.check_user(
            user
        )
    )


    return {

        "id":
            user.id,

        "email":
            user.email,

        "is_premium":
            user.is_premium,

        "usage":
            usage,

    }


# ============================================================
# USAGE
# ============================================================

@router.get(
    "/usage"
)
def usage(
    user=Depends(
        get_current_user
    ),
):

    return (
        usage_meter.check_user(
            user
        )
    )
