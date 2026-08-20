
"""
Newton's Law of Cooling

    Q_dot = h A (Ts - T_inf)

where:

    h     = convective heat-transfer coefficient [W/m^2/K]
    A     = surface area [m^2]
    Ts    = surface temperature
    T_inf = surrounding fluid temperature
"""


from backend.core.calculator import Calculator
from backend.units import unit_system


class NewtonCoolingCalculator(Calculator):

    id = "newton-cooling"

    name = "Newton's Law of Cooling"

    category = "Heat Transfer"

    description = (
        "Calculate convective heat-transfer rate "
        "using Newton's law of cooling."
    )


    def calculate(
        self,
        heat_transfer_coefficient: float,
        area: float,
        surface_temperature: float,
        fluid_temperature: float,
        area_unit: str = "m^2",
        temperature_unit: str = "C",
        heat_rate_output_unit: str = "W",
    ):

        if heat_transfer_coefficient <= 0:

            raise ValueError(
                "heat_transfer_coefficient must "
                "be greater than zero."
            )


        if area <= 0:

            raise ValueError(
                "area must be greater than zero."
            )


        if surface_temperature <= fluid_temperature:

            raise ValueError(
                "surface_temperature must be greater "
                "than fluid_temperature."
            )


        area_si = unit_system.convert(
            area,
            "area",
            area_unit,
            "m^2",
        )


        delta_temperature = (
            surface_temperature
            - fluid_temperature
        )


        heat_rate_si = (
            heat_transfer_coefficient
            * area_si
            * delta_temperature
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

            "temperature_difference":
                delta_temperature,

            "formula":
                "Q̇ = hA(Ts - T∞)",

        }


def calculate_newton_cooling(**kwargs):

    return NewtonCoolingCalculator().calculate(
        **kwargs
    )
