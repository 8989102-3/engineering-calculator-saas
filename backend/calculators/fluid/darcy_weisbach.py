
"""
Darcy-Weisbach Pressure Drop Calculator

The calculator can now operate in two modes:

1. Manual friction factor
2. Automatic friction factor calculation

Pressure drop:

    ΔP = f (L/D) (ρv²/2)
"""


from backend.core.calculator import Calculator
from backend.units import unit_system

from backend.calculators.fluid.friction_factor import (
    FrictionFactorCalculator,
)


class DarcyWeisbachCalculator(Calculator):

    id = "darcy-weisbach"

    name = "Darcy-Weisbach Pressure Drop"

    category = "Fluid Mechanics"

    description = (
        "Calculate pressure loss due to pipe friction "
        "using a specified or automatically calculated "
        "Darcy friction factor."
    )


    def calculate(
        self,
        friction_factor=None,
        pipe_length=1.0,
        diameter=1.0,
        density=1000.0,
        velocity=1.0,

        pipe_length_unit="m",
        diameter_unit="m",
        density_unit="kg/m^3",
        velocity_unit="m/s",

        pressure_output_unit="Pa",

        reynolds_number=None,
        roughness=0.0,
        roughness_unit="m",
    ):

        # ----------------------------------------------------
        # VALIDATION
        # ----------------------------------------------------

        if pipe_length <= 0:

            raise ValueError(
                "pipe_length must be greater than zero."
            )


        if diameter <= 0:

            raise ValueError(
                "diameter must be greater than zero."
            )


        if density <= 0:

            raise ValueError(
                "density must be greater than zero."
            )


        if velocity <= 0:

            raise ValueError(
                "velocity must be greater than zero."
            )


        # ----------------------------------------------------
        # SI CONVERSION
        # ----------------------------------------------------

        length_si = unit_system.convert(
            pipe_length,
            "length",
            pipe_length_unit,
            "m",
        )


        diameter_si = unit_system.convert(
            diameter,
            "length",
            diameter_unit,
            "m",
        )


        density_si = unit_system.convert(
            density,
            "density",
            density_unit,
            "kg/m^3",
        )


        velocity_si = unit_system.convert(
            velocity,
            "velocity",
            velocity_unit,
            "m/s",
        )


        # ----------------------------------------------------
        # FRICTION FACTOR
        # ----------------------------------------------------

        friction_method = "Manual"


        if friction_factor is None:

            if reynolds_number is None:

                raise ValueError(
                    "reynolds_number is required "
                    "when friction_factor is not supplied."
                )


            roughness_si = unit_system.convert(
                roughness,
                "length",
                roughness_unit,
                "m",
            )


            friction_calculator = (
                FrictionFactorCalculator()
            )


            friction_result = (
                friction_calculator.calculate(
                    reynolds_number=
                        reynolds_number,

                    roughness=
                        roughness_si,

                    diameter=
                        diameter_si,
                )
            )


            friction_factor = (
                friction_result[
                    "friction_factor"
                ]
            )


            friction_method = (
                friction_result["method"]
            )


        else:

            if friction_factor <= 0:

                raise ValueError(
                    "friction_factor must be "
                    "greater than zero."
                )


        # ----------------------------------------------------
        # PRESSURE DROP
        # ----------------------------------------------------

        pressure_drop_si = (

            friction_factor

            * (
                length_si
                / diameter_si
            )

            * (
                density_si
                * velocity_si ** 2
                / 2
            )
        )


        pressure_drop = unit_system.convert(
            pressure_drop_si,
            "pressure",
            "Pa",
            pressure_output_unit,
        )


        # ----------------------------------------------------
        # RESULT
        # ----------------------------------------------------

        return {

            "pressure_drop":
                pressure_drop,

            "pressure_drop_unit":
                pressure_output_unit,

            "pressure_drop_si":
                pressure_drop_si,

            "friction_factor":
                friction_factor,

            "friction_method":
                friction_method,

            "formula":
                "ΔP = f(L/D)(ρv²/2)",

        }


def calculate_darcy_weisbach(**kwargs):

    calculator = DarcyWeisbachCalculator()

    return calculator.calculate(**kwargs)
