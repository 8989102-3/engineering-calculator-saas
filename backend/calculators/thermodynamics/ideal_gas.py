
"""
Ideal Gas Law

    P V = n R_u T

where:

    P = absolute pressure [Pa]
    V = volume [m^3]
    n = amount of substance [mol]
    R_u = universal gas constant [J/(mol*K)]
    T = absolute temperature [K]

Important:
Temperature must be absolute temperature.
"""


from backend.core.calculator import Calculator
from backend.units import unit_system


class IdealGasCalculator(Calculator):

    id = "ideal-gas-law"

    name = "Ideal Gas Law"

    category = "Thermodynamics"

    description = (
        "Calculate ideal-gas state variables using "
        "P V = n R T."
    )


    UNIVERSAL_GAS_CONSTANT = (
        8.31446261815324
    )


    def calculate(
        self,
        pressure,
        volume,
        amount,
        temperature,
        pressure_unit="Pa",
        volume_unit="m^3",
        temperature_unit="K",
    ):

        # ----------------------------------------------------
        # VALIDATION
        # ----------------------------------------------------

        if pressure <= 0:

            raise ValueError(
                "pressure must be greater than zero."
            )


        if volume <= 0:

            raise ValueError(
                "volume must be greater than zero."
            )


        if amount <= 0:

            raise ValueError(
                "amount must be greater than zero."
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


        volume_si = unit_system.convert(
            volume,
            "volume",
            volume_unit,
            "m^3",
        )


        temperature_si = unit_system.convert(
            temperature,
            "temperature",
            temperature_unit,
            "K",
        )


        # ----------------------------------------------------
        # IDEAL GAS LAW
        # ----------------------------------------------------

        calculated_amount = (

            pressure_si
            * volume_si
            /
            (
                self.UNIVERSAL_GAS_CONSTANT
                * temperature_si
            )

        )


        # ----------------------------------------------------
        # RESULT
        # ----------------------------------------------------

        return {

            "amount":
                calculated_amount,

            "amount_unit":
                "mol",

            "pressure_si":
                pressure_si,

            "volume_si":
                volume_si,

            "temperature_si":
                temperature_si,

            "gas_constant":
                self.UNIVERSAL_GAS_CONSTANT,

            "formula":
                "PV = nR_uT",

        }


def calculate_ideal_gas(**kwargs):

    return IdealGasCalculator().calculate(
        **kwargs
    )
