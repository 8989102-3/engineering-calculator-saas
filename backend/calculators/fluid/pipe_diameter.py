
"""
Pipe Diameter Calculator

Given volumetric flow rate and desired mean velocity:

    Q = A v

For a circular pipe:

    A = pi D^2 / 4

Therefore:

    D = sqrt(4Q / (pi v))
"""


import math

from backend.core.calculator import Calculator
from backend.units import unit_system


class PipeDiameterCalculator(Calculator):

    id = "pipe-diameter"

    name = "Pipe Diameter"

    category = "Fluid Mechanics"

    description = (
        "Calculate the required circular pipe diameter "
        "from volumetric flow rate and target velocity."
    )


    def calculate(
        self,
        flow_rate: float,
        velocity: float,
        flow_rate_unit: str = "m^3/s",
        velocity_unit: str = "m/s",
        diameter_output_unit: str = "m",
    ):

        if flow_rate <= 0:

            raise ValueError(
                "flow_rate must be greater than zero."
            )


        if velocity <= 0:

            raise ValueError(
                "velocity must be greater than zero."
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


        velocity_si = unit_system.convert(
            velocity,
            "velocity",
            velocity_unit,
            "m/s",
        )


        # ----------------------------------------------------
        # DIAMETER
        # ----------------------------------------------------

        diameter_si = math.sqrt(
            4
            * flow_rate_si
            / (
                math.pi
                * velocity_si
            )
        )


        diameter = unit_system.convert(
            diameter_si,
            "length",
            "m",
            diameter_output_unit,
        )


        return {

            "diameter":
                diameter,

            "diameter_unit":
                diameter_output_unit,

            "diameter_si":
                diameter_si,

            "formula":
                "D = sqrt(4Q / (πv))",

        }


def calculate_pipe_diameter(**kwargs):

    return PipeDiameterCalculator().calculate(
        **kwargs
    )
