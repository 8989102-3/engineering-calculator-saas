
"""
Specific Ideal Gas Relation

    P v = R T

Therefore:

    v = R T / P

and:

    rho = P / (R T)

where:

    P   = absolute pressure [Pa]
    v   = specific volume [m^3/kg]
    R   = specific gas constant [J/(kg*K)]
    T   = absolute temperature [K]
"""


from backend.core.calculator import Calculator
from backend.units import unit_system


class SpecificIdealGasCalculator(Calculator):

    id = "specific-ideal-gas"

    name = "Specific Ideal Gas Relation"

    category = "Thermodynamics"

    description = (
        "Calculate specific volume and density "
        "using P v = R T."
    )


    def calculate(
        self,
        pressure,
        specific_gas_constant,
        temperature,
        pressure_unit="Pa",
        temperature_unit="K",
        specific_volume_output_unit="m^3/kg",
        density_output_unit="kg/m^3",
    ):

        # ----------------------------------------------------
        # VALIDATION
        # ----------------------------------------------------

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


        # ----------------------------------------------------
        # SI CONVERSION
        # ----------------------------------------------------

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


        # ----------------------------------------------------
        # SPECIFIC VOLUME
        # ----------------------------------------------------

        specific_volume_si = (

            specific_gas_constant
            * temperature_si
            / pressure_si

        )


        # ----------------------------------------------------
        # DENSITY
        # ----------------------------------------------------

        density_si = (
            1.0
            / specific_volume_si
        )


        specific_volume = unit_system.convert(
            specific_volume_si,
            "specific_volume",
            "m^3/kg",
            specific_volume_output_unit,
        )


        density = unit_system.convert(
            density_si,
            "density",
            "kg/m^3",
            density_output_unit,
        )


        return {

            "specific_volume":
                specific_volume,

            "specific_volume_unit":
                specific_volume_output_unit,

            "specific_volume_si":
                specific_volume_si,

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
                "Pv = RT",

        }


def calculate_specific_ideal_gas(**kwargs):

    return (
        SpecificIdealGasCalculator()
        .calculate(**kwargs)
    )
