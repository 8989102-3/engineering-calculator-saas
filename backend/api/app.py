from backend.api.billing import router as billing_router
from backend.api.health import router as health_router

from backend.config import (ALLOWED_ORIGINS, TRUSTED_HOSTS)

"""
Engineering Calculator SaaS API.
"""


from typing import Any


from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.trustedhost import TrustedHostMiddleware
from fastapi import (
    FastAPI,
    HTTPException,
    Request,
)


from fastapi.middleware.cors import (
    CORSMiddleware,
)


from pydantic import (
    BaseModel,
    Field,
)


from backend.calculator_registry import (
    registry,
)


from backend.calculator_metadata import (
    get_or_generate_metadata,
)


from backend.api.auth import (
    router as auth_router,
    get_current_user,
)


from backend.api.history import (
    router as history_router,
)


from backend.auth.meter import (
    usage_meter,
)


from backend.database.history import (
    history_repository,
)


from backend.database.init import (
    initialize_database,
)


# ============================================================
# DATABASE
# ============================================================

initialize_database()


# ============================================================
# APPLICATION
# ============================================================

app = FastAPI(

    title="Engineering Calculator API",

    description=(
        "Engineering calculation API "
        "for fluid mechanics, heat transfer, "
        "and thermodynamics."
    ),

    version="1.3.0",

)


# ============================================================
# CORS
# ============================================================

app.add_middleware(

    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],

)


# ============================================================
# ROUTERS
# ============================================================

app.include_router(
    auth_router
)

app.include_router(
    history_router
)


# ============================================================
# REQUEST MODEL
# ============================================================

class CalculationRequest(
    BaseModel
):

    inputs: dict[str, Any] = Field(
        default_factory=dict
    )


# ============================================================
# REGISTRY
# ============================================================

def get_registered_calculator(
    calculator_id: str,
):

    try:

        return registry.get(
            calculator_id
        )

    except KeyError:

        raise HTTPException(

            status_code=404,

            detail=(
                f"Calculator "
                f"'{calculator_id}' "
                f"not found."
            ),

        )


# ============================================================
# SERIALIZATION
# ============================================================

def calculator_to_dict(
    calculator,
):

    return {

        "id":
            calculator.id,

        "name":
            calculator.name,

        "category":
            calculator.category,

        "description":
            getattr(
                calculator,
                "description",
                "",
            ),

    }


# ============================================================
# HEALTH
# ============================================================

@app.get(
    "/api/health"
)
def health():

    return {

        "status":
            "ok",

        "service":
            "engineering-calculator-api",

    }


# ============================================================
# CALCULATORS
# ============================================================

@app.get(
    "/api/calculators"
)
def list_calculators():

    calculators = []


    for calculator in registry.all():

        item = (
            calculator_to_dict(
                calculator
            )
        )


        item[
            "metadata"
        ] = get_or_generate_metadata(

            calculator.id,

            calculator,

        )


        calculators.append(
            item
        )


    return {

        "count":
            len(calculators),

        "calculators":
            calculators,

    }


@app.get(
    "/api/calculators/{calculator_id}"
)
def get_calculator(
    calculator_id: str,
):

    calculator = (
        get_registered_calculator(
            calculator_id
        )
    )


    result = (
        calculator_to_dict(
            calculator
        )
    )


    result[
        "metadata"
    ] = get_or_generate_metadata(

        calculator_id,

        calculator,

    )


    return result


@app.get(
    "/api/calculators/"
    "{calculator_id}/metadata"
)
def get_calculator_metadata_api(
    calculator_id: str,
):

    calculator = (
        get_registered_calculator(
            calculator_id
        )
    )


    return {

        "calculator":
            calculator_to_dict(
                calculator
            ),

        "metadata":
            get_or_generate_metadata(

                calculator_id,

                calculator,

            ),

    }


# ============================================================
# CALCULATE
# ============================================================

@app.post(
    "/api/calculators/"
    "{calculator_id}/calculate"
)
def calculate(

    calculator_id: str,

    request: CalculationRequest,

    http_request: Request,

):

    calculator = (
        get_registered_calculator(
            calculator_id
        )
    )


    # --------------------------------------------------------
    # AUTHENTICATION
    # --------------------------------------------------------

    user = None


    authorization = (
        http_request.headers.get(
            "Authorization"
        )
    )


    if authorization:

        try:

            from backend.api.auth import (
                get_current_user,
            )

            from fastapi.security import (
                HTTPAuthorizationCredentials,
            )


            scheme, token = (
                authorization.split(
                    " ",
                    1
                )
            )


            if (
                scheme.lower()
                !=
                "bearer"
            ):

                raise ValueError


            credentials = (
                HTTPAuthorizationCredentials(

                    scheme=scheme,

                    credentials=token,

                )
            )


            user = (
                get_current_user(
                    credentials
                )
            )


        except HTTPException:

            raise

        except Exception:

            raise HTTPException(

                status_code=401,

                detail="Invalid access token.",

            )


    # --------------------------------------------------------
    # USAGE CHECK
    # --------------------------------------------------------

    if user is not None:

        usage = (
            usage_meter.check_user(
                user
            )
        )


        if not usage["allowed"]:

            raise HTTPException(

                status_code=429,

                detail=(
                    "Calculation quota "
                    "exceeded."
                ),

            )


    else:

        client_identifier = (
            http_request.client.host
            if http_request.client
            else
            "anonymous"
        )


        usage = (
            usage_meter.check_anonymous(
                client_identifier
            )
        )


        if not usage["allowed"]:

            raise HTTPException(

                status_code=429,

                detail=(
                    "Anonymous daily "
                    "calculation limit "
                    "exceeded. Create a "
                    "free account for a "
                    "larger quota."
                ),

            )


    # --------------------------------------------------------
    # EXECUTE CALCULATOR
    # --------------------------------------------------------

    try:

        result = calculator.calculate(
            **request.inputs
        )


    except ValueError as exc:

        raise HTTPException(

            status_code=422,

            detail=str(exc),

        )


    except TypeError as exc:

        raise HTTPException(

            status_code=422,

            detail=str(exc),

        )


    except Exception as exc:

        raise HTTPException(

            status_code=500,

            detail=(
                "Calculator execution "
                f"failed: {exc}"
            ),

        )


    # --------------------------------------------------------
    # CONSUME QUOTA
    # --------------------------------------------------------

    if user is not None:

        from backend.auth.users import (
            user_repository,
        )


        user_repository.increment_usage(
            user.id
        )


        # ----------------------------------------------------
        # PERSIST AUTHENTICATED CALCULATION
        # ----------------------------------------------------

        history_repository.create(

            user_id=user.id,

            calculator_id=calculator.id,

            calculator_name=calculator.name,

            category=calculator.category,

            inputs=request.inputs,

            results=result,

        )


    else:

        usage_meter.consume_anonymous(
            client_identifier
        )


    return {

        "calculator":
            calculator_to_dict(
                calculator
            ),

        "inputs":
            request.inputs,

        "results":
            result,

    }


# Production health/readiness endpoints.
try:

    app.include_router(
        health_router
    )

except Exception:

    pass


# Billing and subscription API.
try:

    app.include_router(
        billing_router
    )

except Exception:

    pass


# ============================================================
# PRODUCTION CORS
# ============================================================

try:

    app.add_middleware(

        CORSMiddleware,

        allow_origins=(
            ALLOWED_ORIGINS
        ),

        allow_credentials=True,

        allow_methods=[
            "GET",
            "POST",
            "PUT",
            "PATCH",
            "DELETE",
            "OPTIONS",
        ],

        allow_headers=[
            "*"
        ],

    )

except Exception:

    pass


# ============================================================
# TRUSTED HOSTS
# ============================================================

if TRUSTED_HOSTS:

    try:

        app.add_middleware(

            TrustedHostMiddleware,

            allowed_hosts=(
                TRUSTED_HOSTS
            ),

        )

    except Exception:

        pass


# ============================================================
# SECURITY HEADERS
# ============================================================

try:

    from starlette.middleware.base import (
        BaseHTTPMiddleware,
    )

    class SecurityHeadersMiddleware(
        BaseHTTPMiddleware
    ):

        async def dispatch(
            self,
            request,
            call_next,
        ):

            response = await call_next(
                request
            )


            response.headers[
                "X-Content-Type-Options"
            ] = "nosniff"


            response.headers[
                "X-Frame-Options"
            ] = "DENY"


            response.headers[
                "Referrer-Policy"
            ] = "strict-origin-when-cross-origin"


            response.headers[
                "Permissions-Policy"
            ] = (
                "camera=(), "
                "microphone=(), "
                "geolocation=()"
            )


            return response


    app.add_middleware(
        SecurityHeadersMiddleware
    )

except Exception:

    pass
