
"""
Isochoric process.

For an ideal gas at constant volume:

    P1 / T1 = P2 / T2

Therefore:

    P2 = P1 T2 / T1
"""


from backend.core.calculator import Calculator
from backend.units import unit_system


class IsochoricProcessCalculator(Calculator):

    id = "isochoric-process"

    name = "Isochoric Process"

    category = "Thermodynamics"

    description = (
        "Calculate final pressure for an ideal-gas "
        "constant-volume process."
    )


    def calculate(
        self,
        pressure_initial,
        temperature_initial,
        temperature_final,
        pressure_unit="Pa",
        temperature_unit="K",
        pressure_output_unit="Pa",
    ):

        if pressure_initial <= 0:

            raise ValueError(
                "Initial pressure must be positive."
            )


        if temperature_initial <= 0:

            raise ValueError(
                "Initial temperature must be positive."
            )


        if temperature_final <= 0:

            raise ValueError(
                "Final temperature must be positive."
            )


        p1 = unit_system.to_si(
            pressure_initial,
            "pressure",
            pressure_unit,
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


        p2 = (
            p1
            * t2
            / t1
        )


        pressure_output = unit_system.from_si(
            p2,
            "pressure",
            pressure_output_unit,
        )


        return {

            "pressure_final":
                pressure_output,

            "pressure_final_unit":
                pressure_output_unit,

            "pressure_final_si":
                p2,

            "temperature_initial_si":
                t1,

            "temperature_final_si":
                t2,

            "invariant":
                p1 / t1,

            "formula":
                "P1/T1 = P2/T2",

        }
