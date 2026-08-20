
"""
Isobaric process.

For an ideal gas at constant pressure:

    V1 / T1 = V2 / T2

Therefore:

    V2 = V1 T2 / T1
"""


from backend.core.calculator import Calculator
from backend.units import unit_system


class IsobaricProcessCalculator(Calculator):

    id = "isobaric-process"

    name = "Isobaric Process"

    category = "Thermodynamics"

    description = (
        "Calculate final volume for an ideal-gas "
        "constant-pressure process."
    )


    def calculate(
        self,
        volume_initial,
        temperature_initial,
        temperature_final,
        volume_unit="m^3",
        temperature_unit="K",
        volume_output_unit="m^3",
    ):

        if volume_initial <= 0:

            raise ValueError(
                "Initial volume must be positive."
            )


        if temperature_initial <= 0:

            raise ValueError(
                "Initial temperature must be positive."
            )


        if temperature_final <= 0:

            raise ValueError(
                "Final temperature must be positive."
            )


        v1 = unit_system.to_si(
            volume_initial,
            "volume",
            volume_unit,
        )


        t1 = unit_system.to_si(
            temperature_initial,
            "temperature",
            temperature_unit,
        )


        t2 = unit_system.to_si(
            temperature_final,
            "temperature",
            temperature_unit,
        )


        v2 = (
            v1
            * t2
            / t1
        )


        volume_output = unit_system.from_si(
            v2,
            "volume",
            volume_output_unit,
        )


        return {

            "volume_final":
                volume_output,

            "volume_final_unit":
                volume_output_unit,

            "volume_final_si":
                v2,

            "temperature_initial_si":
                t1,

            "temperature_final_si":
                t2,

            "invariant":
                v1 / t1,

            "formula":
                "V1/T1 = V2/T2",

        }
