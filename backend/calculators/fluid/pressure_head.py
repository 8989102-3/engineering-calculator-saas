
"""
Pressure and Hydraulic Head

Hydraulic head:

    H = P / (rho g)

Pressure from head:

    P = rho g H

Pressure is gauge/absolute agnostic here.
The calculator simply converts the supplied
pressure or head according to the equations.
"""


from backend.core.calculator import Calculator
from backend.units import unit_system


class HydraulicHeadCalculator(Calculator):

    id = "hydraulic-head"

    name = "Hydraulic Head"

    category = "Fluid Mechanics"

    description = (
        "Calculate hydraulic head from pressure "
        "and fluid density."
    )


    GRAVITY = 9.80665


    def calculate(
        self,
        pressure,
        density,
        pressure_unit="Pa",
        density_unit="kg/m^3",
        head_output_unit="m",
    ):

        if density <= 0:

            raise ValueError(
                "density must be greater than zero."
            )


        pressure_si = unit_system.convert(
            pressure,
            "pressure",
            pressure_unit,
            "Pa",
        )


        density_si = unit_system.convert(
            density,
            "density",
            density_unit,
            "kg/m^3",
        )


        head_si = (
            pressure_si
            / (
                density_si
                * self.GRAVITY
            )
        )


        head = unit_system.convert(
            head_si,
            "length",
            "m",
            head_output_unit,
        )


        return {

            "head":
                head,

            "head_unit":
                head_output_unit,

            "head_si":
                head_si,

            "formula":
                "H = P/(ρg)",

            "gravity":
                self.GRAVITY,

        }


def calculate_hydraulic_head(**kwargs):

    return HydraulicHeadCalculator().calculate(
        **kwargs
    )


class PressureFromHeadCalculator(Calculator):

    id = "pressure-from-head"

    name = "Pressure From Hydraulic Head"

    category = "Fluid Mechanics"

    description = (
        "Calculate pressure from hydraulic head "
        "and fluid density."
    )


    GRAVITY = 9.80665


    def calculate(
        self,
        head,
        density,
        head_unit="m",
        density_unit="kg/m^3",
        pressure_output_unit="Pa",
    ):

        if head < 0:

            raise ValueError(
                "head cannot be negative."
            )


        if density <= 0:

            raise ValueError(
                "density must be greater than zero."
            )


        head_si = unit_system.convert(
            head,
            "length",
            head_unit,
            "m",
        )


        density_si = unit_system.convert(
            density,
            "density",
            density_unit,
            "kg/m^3",
        )


        pressure_si = (
            density_si
            * self.GRAVITY
            * head_si
        )


        pressure = unit_system.convert(
            pressure_si,
            "pressure",
            "Pa",
            pressure_output_unit,
        )


        return {

            "pressure":
                pressure,

            "pressure_unit":
                pressure_output_unit,

            "pressure_si":
                pressure_si,

            "formula":
                "P = ρgH",

            "gravity":
                self.GRAVITY,

        }


def calculate_pressure_from_head(**kwargs):

    return PressureFromHeadCalculator().calculate(
        **kwargs
    )
