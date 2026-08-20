
"""
Continuity Equation Calculator

For a circular pipe:

    Q = A v

where:

    A = pi D^2 / 4
"""


from backend.core.calculator import Calculator
from backend.units import unit_system

from backend.calculators.fluid.pipe_geometry import (
    circular_area,
)


class ContinuityCalculator(Calculator):

    id = "continuity-equation"

    name = "Continuity Equation"

    category = "Fluid Mechanics"

    description = (
        "Calculate volumetric flow rate from circular "
        "pipe diameter and mean velocity."
    )


    def calculate(
        self,
        diameter,
        velocity,
        diameter_unit="m",
        velocity_unit="m/s",
        flow_rate_output_unit="m^3/s",
    ):

        if diameter <= 0:

            raise ValueError(
                "diameter must be greater than zero."
            )


        if velocity <= 0:

            raise ValueError(
                "velocity must be greater than zero."
            )


        diameter_si = unit_system.convert(
            diameter,
            "length",
            diameter_unit,
            "m",
        )


        velocity_si = unit_system.convert(
            velocity,
            "velocity",
            velocity_unit,
            "m/s",
        )


        area = circular_area(
            diameter_si
        )


        flow_rate_si = (
            area * velocity_si
        )


        flow_rate = unit_system.convert(
            flow_rate_si,
            "flow_rate",
            "m^3/s",
            flow_rate_output_unit,
        )


        return {

            "flow_rate":
                flow_rate,

            "flow_rate_unit":
                flow_rate_output_unit,

            "flow_rate_si":
                flow_rate_si,

            "cross_sectional_area":
                area,

            "formula":
                "Q = A v",

            "si_values": {

                "diameter":
                    diameter_si,

                "velocity":
                    velocity_si,

            },

        }


def calculate_continuity(
    diameter,
    velocity,
    diameter_unit="m",
    velocity_unit="m/s",
    flow_rate_output_unit="m^3/s",
):

    return ContinuityCalculator().calculate(

        diameter=diameter,

        velocity=velocity,

        diameter_unit=diameter_unit,

        velocity_unit=velocity_unit,

        flow_rate_output_unit=
            flow_rate_output_unit,
    )
