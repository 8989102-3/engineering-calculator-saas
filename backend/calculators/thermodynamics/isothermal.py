
"""
Isothermal process.

For an ideal gas at constant temperature:

    P1 V1 = P2 V2

Therefore:

    P2 = P1 V1 / V2
"""


from backend.core.calculator import Calculator
from backend.units import unit_system


class IsothermalProcessCalculator(Calculator):

    id = "isothermal-process"

    name = "Isothermal Process"

    category = "Thermodynamics"

    description = (
        "Calculate final pressure for an ideal-gas "
        "isothermal process."
    )


    def calculate(
        self,
        pressure_initial,
        volume_initial,
        volume_final,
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
            * v1
            / v2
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

            "volume_initial_si":
                v1,

            "volume_final_si":
                v2,

            "invariant":
                p1 * v1,

            "formula":
                "P1 V1 = P2 V2",

        }
