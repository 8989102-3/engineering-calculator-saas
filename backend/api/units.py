
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from backend.units import unit_system


router = APIRouter(
    prefix="/api/units",
    tags=["Units"],
)


class ConversionRequest(BaseModel):

    value: float

    quantity: str

    from_unit: str

    to_unit: str


@router.get("")
def list_quantities():

    quantities = {}

    for quantity in unit_system._units:

        quantities[quantity] = (
            unit_system.available_units(quantity)
        )

    return {
        "quantities": quantities
    }


@router.get("/{quantity}")
def list_units(quantity: str):

    try:

        return {
            "quantity": quantity,
            "units": unit_system.available_units(
                quantity
            ),
        }

    except ValueError as exc:

        raise HTTPException(
            status_code=404,
            detail=str(exc),
        )


@router.post("/convert")
def convert_units(
    request: ConversionRequest
):

    try:

        result = unit_system.convert(
            value=request.value,
            quantity=request.quantity,
            from_unit=request.from_unit,
            to_unit=request.to_unit,
        )

        return {
            "value": request.value,
            "quantity": request.quantity,
            "from_unit": request.from_unit,
            "to_unit": request.to_unit,
            "result": result,
        }

    except ValueError as exc:

        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )
