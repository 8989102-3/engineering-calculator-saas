
"""
Plane Wall Conduction Calculator

Fourier's law for one-dimensional steady conduction:

    Q_dot = k A (T1 - T2) / L

where:

    Q_dot = heat-transfer rate [W]
    k     = thermal conductivity [W/(m*K)]
    A     = area [m^2]
    T1-T2 = temperature difference [K]
    L     = wall thickness [m]
"""


from backend.core.calculator import Calculator
from backend.units import unit_system


class PlaneWallConductionCalculator(Calculator):

    id = "plane-wall-conduction"

    name = "Plane Wall Conduction"

    category = "Heat Transfer"

    description = (
        "Calculate steady one-dimensional heat transfer "
        "through a plane wall using Fourier's law."
    )


    def calculate(
        self,
        thermal_conductivity: float,
        area: float,
        temperature_hot: float,
        temperature_cold: float,
        thickness: float,
        area_unit: str = "m^2",
        temperature_unit: str = "C",
        thickness_unit: str = "m",
        heat_rate_output_unit: str = "W",
    ):

        # ----------------------------------------------------
        # VALIDATION
        # ----------------------------------------------------

        if thermal_conductivity <= 0:

            raise ValueError(
                "thermal_conductivity must be greater than zero."
            )


        if area <= 0:

            raise ValueError(
                "area must be greater than zero."
            )


        if thickness <= 0:

            raise ValueError(
                "thickness must be greater than zero."
            )


        if temperature_hot <= temperature_cold:

            raise ValueError(
                "temperature_hot must be greater "
                "than temperature_cold."
            )


        # ----------------------------------------------------
        # UNIT CONVERSION
        # ----------------------------------------------------

        area_si = unit_system.convert(
            area,
            "area",
            area_unit,
            "m^2",
        )


        thickness_si = unit_system.convert(
            thickness,
            "length",
            thickness_unit,
            "m",
        )


        # ----------------------------------------------------
        # TEMPERATURE DIFFERENCE
        #
        # ΔT has the same numerical magnitude in
        # Celsius and Kelvin.
        # ----------------------------------------------------

        delta_temperature = (
            temperature_hot
            - temperature_cold
        )


        # ----------------------------------------------------
        # FOURIER'S LAW
        # ----------------------------------------------------

        heat_rate_si = (

            thermal_conductivity
            * area_si
            * delta_temperature
            / thickness_si

        )


        # ----------------------------------------------------
        # OUTPUT UNIT
        # ----------------------------------------------------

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

            "temperature_difference":
                delta_temperature,

            "formula":
                "Q̇ = kA(T_hot - T_cold)/L",

        }


def calculate_plane_wall_conduction(**kwargs):

    return PlaneWallConductionCalculator().calculate(
        **kwargs
    )
