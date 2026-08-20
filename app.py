
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from backend.api.calculators import (
    router as calculator_router,
)

from backend.api.units import (
    router as units_router,
)


BASE_DIR = Path(__file__).resolve().parent

FRONTEND_DIR = BASE_DIR / "frontend"


app = FastAPI(
    title="Engineering Calculator SaaS",
    version="0.2.0",
    description=(
        "Engineering calculation and "
        "unit-conversion platform."
    ),
)


app.include_router(
    calculator_router
)

app.include_router(
    units_router
)


app.mount(
    "/static",
    StaticFiles(
        directory=FRONTEND_DIR
    ),
    name="static",
)


@app.get("/")
def home():

    return FileResponse(
        FRONTEND_DIR / "index.html"
    )


@app.get("/health")
def health():

    return {
        "status": "ok",
        "service": "engineering-calculator-saas",
        "version": "0.2.0",
    }
