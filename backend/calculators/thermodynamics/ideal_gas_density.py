
"""
Ideal Gas Density

    rho = P / (R T)

where:

    rho = density [kg/m^3]
    P   = absolute pressure [Pa]
    R   = specific gas constant [J/(kg*K)]
    T   = absolute temperature [K]
"""


from backend.core.calculator import Calculator
from backend.units import unit_system


class IdealGasDensityCalculator(Calculator):

    id = "ideal-gas-density"

    name = "Ideal Gas Density"

    category = "Thermodynamics"

    description = (
        "Calculate ideal-gas density from absolute "
        "pressure, temperature, and specific gas constant."
    )


    def calculate(
        self,
        pressure,
        specific_gas_constant,
        temperature,
        pressure_unit="Pa",
        temperature_unit="K",
        density_output_unit="kg/m^3",
    ):

        if pressure <= 0:

            raise ValueError(
                "pressure must be greater than zero."
            )


        if specific_gas_constant <= 0:

            raise ValueError(
                "specific_gas_constant must "
                "be greater than zero."
            )


        if temperature <= 0:

            raise ValueError(
                "temperature must be greater than zero Kelvin."
            )


        pressure_si = unit_system.convert(
            pressure,
            "pressure",
            pressure_unit,
            "Pa",
        )


        temperature_si = unit_system.convert(
            temperature,
            "temperature",
            temperature_unit,
            "K",
        )


        density_si = (

            pressure_si
            /
            (
                specific_gas_constant
                * temperature_si
            )

        )


        density = unit_system.convert(
            density_si,
            "density",
            "kg/m^3",
            density_output_unit,
        )


        return {

            "density":
                density,

            "density_unit":
                density_output_unit,

            "density_si":
                density_si,

            "pressure_si":
                pressure_si,

            "temperature_si":
                temperature_si,

            "specific_gas_constant":
                specific_gas_constant,

            "formula":
                "ρ = P/(RT)",

        }


def calculate_ideal_gas_density(**kwargs):

    return (
        IdealGasDensityCalculator()
        .calculate(**kwargs)
    )
