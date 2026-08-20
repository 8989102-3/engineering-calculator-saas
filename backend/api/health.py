
from fastapi import APIRouter


router = APIRouter(
    prefix="/api",
    tags=["health"],
)


@router.get(
    "/health"
)
def health():

    return {

        "status":
            "ok",

        "service":
            "engineering-calculator",

    }


@router.get(
    "/ready"
)
def ready():

    return {

        "status":
            "ready",

    }
