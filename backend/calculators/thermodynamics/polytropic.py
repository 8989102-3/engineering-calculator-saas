
"""
Polytropic process.

The process relationship is:

    P V^n = constant

Therefore:

    P2 = P1 (V1/V2)^n

where n is the polytropic exponent.
"""


from backend.core.calculator import Calculator
from backend.units import unit_system


class PolytropicProcessCalculator(Calculator):

    id = "polytropic-process"

    name = "Polytropic Process"

    category = "Thermodynamics"

    description = (
        "Calculate final pressure for a polytropic "
        "ideal-gas process."
    )


    def calculate(
        self,
        pressure_initial,
        volume_initial,
        volume_final,
        exponent,
        pressure_unit="Pa",
        volume_unit="m^3",
        pressure_output_unit="Pa",
    ):

        if pressure_initial <= 0:

            raise ValueError(
                "Initial pressure must be positive."
            )


        if volume_initial <= 0:

            raise ValueError(
                "Initial volume must be positive."
            )


        if volume_final <= 0:

            raise ValueError(
                "Final volume must be positive."
            )


        p1 = unit_system.to_si(
            pressure_initial,
            "pressure",
            pressure_unit,
        )


        v1 = unit_system.to_si(
            volume_initial,
            "volume",
            volume_unit,
        )


        v2 = unit_system.to_si(
            volume_final,
            "volume",
            volume_unit,
        )


        p2 = (
            p1
            * (v1 / v2) ** exponent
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

            "exponent":
                exponent,

            "invariant":
                p1 * (v1 ** exponent),

            "formula":
                "P V^n = constant",

        }
