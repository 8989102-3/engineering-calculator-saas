
"""
Cylindrical Wall Conduction

For steady radial conduction through a cylindrical wall:

    R = ln(r2/r1) / (2*pi*k*L)

and:

    Q_dot = (T1 - T2) / R

where:

    r1 = inner radius
    r2 = outer radius
    L  = cylinder length
    k  = thermal conductivity
"""


import math

from backend.core.calculator import Calculator
from backend.units import unit_system


class CylindricalWallConductionCalculator(Calculator):

    id = "cylindrical-wall-conduction"

    name = "Cylindrical Wall Conduction"

    category = "Heat Transfer"

    description = (
        "Calculate radial heat transfer through "
        "a cylindrical wall."
    )


    def calculate(
        self,
        thermal_conductivity,
        inner_radius,
        outer_radius,
        length,
        temperature_inner,
        temperature_outer,
        radius_unit="m",
        length_unit="m",
        heat_rate_output_unit="W",
    ):

        # ----------------------------------------------------
        # VALIDATION
        # ----------------------------------------------------

        if thermal_conductivity <= 0:

            raise ValueError(
                "thermal_conductivity must be "
                "greater than zero."
            )


        if inner_radius <= 0:

            raise ValueError(
                "inner_radius must be greater "
                "than zero."
            )


        if outer_radius <= inner_radius:

            raise ValueError(
                "outer_radius must be greater "
                "than inner_radius."
            )


        if length <= 0:

            raise ValueError(
                "length must be greater than zero."
            )


        if temperature_inner <= temperature_outer:

            raise ValueError(
                "temperature_inner must be greater "
                "than temperature_outer."
            )


        # ----------------------------------------------------
        # SI CONVERSION
        # ----------------------------------------------------

        inner_radius_si = unit_system.convert(
            inner_radius,
            "length",
            radius_unit,
            "m",
        )


        outer_radius_si = unit_system.convert(
            outer_radius,
            "length",
            radius_unit,
            "m",
        )


        length_si = unit_system.convert(
            length,
            "length",
            length_unit,
            "m",
        )


        # ----------------------------------------------------
        # THERMAL RESISTANCE
        # ----------------------------------------------------

        resistance = (
            math.log(
                outer_radius_si
                / inner_radius_si
            )
            /
            (
                2
                * math.pi
                * thermal_conductivity
                * length_si
            )
        )


        # ----------------------------------------------------
        # HEAT TRANSFER
        # ----------------------------------------------------

        delta_temperature = (
            temperature_inner
            - temperature_outer
        )


        heat_rate_si = (
            delta_temperature
            / resistance
        )


        heat_rate = unit_system.convert(
            heat_rate_si,
            "power",
            "W",
            heat_rate_output_unit,
        )


        return {

            "heat_rate":
                heat_rate,

            "heat_rate_unit":
                heat_rate_output_unit,

            "heat_rate_si":
                heat_rate_si,

            "thermal_resistance":
                resistance,

            "resistance_unit":
                "K/W",

            "temperature_difference":
                delta_temperature,

            "formula":
                "R = ln(r2/r1)/(2πkL)",

        }


def calculate_cylindrical_conduction(
    **kwargs
):

    return (
        CylindricalWallConductionCalculator()
        .calculate(**kwargs)
    )
