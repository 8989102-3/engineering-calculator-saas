
"""
Pipe Velocity Calculator

Equation:

    Q = A v

Therefore:

    v = Q / A
"""


from backend.core.calculator import Calculator
from backend.units import unit_system

from backend.calculators.fluid.pipe_geometry import (
    circular_area,
)


class PipeVelocityCalculator(Calculator):

    id = "pipe-velocity"

    name = "Pipe Velocity"

    category = "Fluid Mechanics"

    description = (
        "Calculate mean pipe velocity from volumetric "
        "flow rate and pipe diameter."
    )


    def calculate(
        self,
        flow_rate: float,
        diameter: float,
        flow_rate_unit: str = "m^3/s",
        diameter_unit: str = "m",
        velocity_output_unit: str = "m/s",
    ):

        if flow_rate <= 0:

            raise ValueError(
                "flow_rate must be greater than zero."
            )


        if diameter <= 0:

            raise ValueError(
                "diameter must be greater than zero."
            )


        # ----------------------------------------------------
        # SI CONVERSION
        # ----------------------------------------------------

        flow_rate_si = unit_system.convert(
            flow_rate,
            "flow_rate",
            flow_rate_unit,
            "m^3/s",
        )


        diameter_si = unit_system.convert(
            diameter,
            "length",
            diameter_unit,
            "m",
        )


        # ----------------------------------------------------
        # AREA
        # ----------------------------------------------------

        area = circular_area(
            diameter_si
        )


        # ----------------------------------------------------
        # VELOCITY
        # ----------------------------------------------------

        velocity_si = (
            flow_rate_si / area
        )


        velocity = unit_system.convert(
            velocity_si,
            "velocity",
            "m/s",
            velocity_output_unit,
        )


        return {

            "velocity":
                velocity,

            "velocity_unit":
                velocity_output_unit,

            "velocity_si":
                velocity_si,

            "area":
                area,

            "formula":
                "v = Q / A",

        }


def calculate_pipe_velocity(**kwargs):

    return PipeVelocityCalculator().calculate(
        **kwargs
    )
