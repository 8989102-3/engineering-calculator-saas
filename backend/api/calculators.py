
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from backend.calculator_registry import registry


router = APIRouter(
    prefix="/api",
    tags=["Calculators"],
)


# ============================================================
# REYNOLDS REQUEST
# ============================================================

class ReynoldsRequest(BaseModel):

    density: float = Field(gt=0)

    velocity: float = Field(gt=0)

    diameter: float = Field(gt=0)

    dynamic_viscosity: float = Field(gt=0)

    density_unit: str = "kg/m^3"

    velocity_unit: str = "m/s"

    diameter_unit: str = "m"

    dynamic_viscosity_unit: str = "Pa*s"


# ============================================================
# LIST CALCULATORS
# ============================================================

@router.get("/calculators")
def list_calculators():

    return {
        "calculators": registry.metadata()
    }


# ============================================================
# CALCULATOR INFORMATION
# ============================================================

@router.get("/calculators/{calculator_id}")
def calculator_information(
    calculator_id: str
):

    try:

        calculator = registry.get(
            calculator_id
        )

        return {
            "id": calculator.id,
            "name": calculator.name,
            "category": calculator.category,
            "description": calculator.description,
        }

    except KeyError as exc:

        raise HTTPException(
            status_code=404,
            detail=str(exc),
        )


# ============================================================
# REYNOLDS CALCULATOR
# ============================================================

@router.post("/calculators/reynolds")
def reynolds_calculator(
    request: ReynoldsRequest
):

    try:

        calculator = registry.get(
            "reynolds-number"
        )

        result = calculator.calculate(
            density=request.density,
            velocity=request.velocity,
            diameter=request.diameter,
            dynamic_viscosity=request.dynamic_viscosity,

            density_unit=request.density_unit,
            velocity_unit=request.velocity_unit,
            diameter_unit=request.diameter_unit,
            dynamic_viscosity_unit=(
                request.dynamic_viscosity_unit
            ),
        )

        return {
            "success": True,
            "calculator": calculator.name,
            "result": result,
        }

    except (TypeError, ValueError) as exc:

        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )
