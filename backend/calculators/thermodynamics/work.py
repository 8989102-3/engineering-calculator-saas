
"""
Thermodynamic work calculations.

Sign convention:

    W > 0
        Work done BY the system.

    W < 0
        Work done ON the system.

For boundary work:

    W = integral(P dV)

The calculators below implement the analytical expressions
for common ideal-gas processes.
"""


from backend.core.calculator import Calculator
from backend.units import unit_system


class BoundaryWorkCalculator(Calculator):

    id = "boundary-work"

    name = "Boundary Work"

    category = "Thermodynamics"

    description = (
        "Calculate boundary work for constant-pressure "
        "expansion or compression."
    )


    def calculate(
        self,
        pressure,
        volume_initial,
        volume_final,
        pressure_unit="Pa",
        volume_unit="m^3",
        work_output_unit="J",
    ):

        if pressure <= 0:

            raise ValueError(
                "Pressure must be positive."
            )


        if volume_initial <= 0:

            raise ValueError(
                "Initial volume must be positive."
            )


        if volume_final <= 0:

            raise ValueError(
                "Final volume must be positive."
            )


        pressure_si = unit_system.to_si(
            pressure,
            "pressure",
            pressure_unit,
        )


        volume_initial_si = unit_system.to_si(
            volume_initial,
            "volume",
            volume_unit,
        )


        volume_final_si = unit_system.to_si(
            volume_final,
            "volume",
            volume_unit,
        )


        work_si = (
            pressure_si
            * (
                volume_final_si
                - volume_initial_si
            )
        )


        work = unit_system.from_si(
            work_si,
            "energy",
            work_output_unit,
        )


        return {

            "work":
                work,

            "work_unit":
                work_output_unit,

            "work_si":
                work_si,

            "pressure_si":
                pressure_si,

            "volume_initial_si":
                volume_initial_si,

            "volume_final_si":
                volume_final_si,

            "formula":
                "W = P(V2 - V1)",

        }


class IsothermalWorkCalculator(Calculator):

    id = "isothermal-work"

    name = "Isothermal Work"

    category = "Thermodynamics"

    description = (
        "Calculate reversible isothermal ideal-gas work."
    )


    def calculate(
        self,
        pressure_initial,
        volume_initial,
        volume_final,
        pressure_unit="Pa",
        volume_unit="m^3",
        work_output_unit="J",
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


        work_si = (
            p1
            * v1
            * __import__("math").log(
                v2 / v1
            )
        )


        work = unit_system.from_si(
            work_si,
            "energy",
            work_output_unit,
        )


        return {

            "work":
                work,

            "work_unit":
                work_output_unit,

            "work_si":
                work_si,

            "formula":
                "W = P1 V1 ln(V2/V1)",

        }


class IsobaricWorkCalculator(Calculator):

    id = "isobaric-work"

    name = "Isobaric Work"

    category = "Thermodynamics"

    description = (
        "Calculate work for a constant-pressure process."
    )


    def calculate(
        self,
        pressure,
        volume_initial,
        volume_final,
        pressure_unit="Pa",
        volume_unit="m^3",
        work_output_unit="J",
    ):

        return BoundaryWorkCalculator().calculate(

            pressure=pressure,

            volume_initial=volume_initial,

            volume_final=volume_final,

            pressure_unit=pressure_unit,

            volume_unit=volume_unit,

            work_output_unit=work_output_unit,

        )


class IsochoricWorkCalculator(Calculator):

    id = "isochoric-work"

    name = "Isochoric Work"

    category = "Thermodynamics"

    description = (
        "Calculate work for a constant-volume process."
    )


    def calculate(
        self,
        work_output_unit="J",
    ):

        work_si = 0.0


        work = unit_system.from_si(
            work_si,
            "energy",
            work_output_unit,
        )


        return {

            "work":
                work,

            "work_unit":
                work_output_unit,

            "work_si":
                work_si,

            "formula":
                "W = 0",

        }


class PolytropicWorkCalculator(Calculator):

    id = "polytropic-work"

    name = "Polytropic Work"

    category = "Thermodynamics"

    description = (
        "Calculate work for a polytropic process."
    )


    def calculate(
        self,
        pressure_initial,
        volume_initial,
        volume_final,
        exponent,
        pressure_unit="Pa",
        volume_unit="m^3",
        work_output_unit="J",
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


        if exponent == 1:

            return IsothermalWorkCalculator().calculate(

                pressure_initial=pressure_initial,

                volume_initial=volume_initial,

                volume_final=volume_final,

                pressure_unit=pressure_unit,

                volume_unit=volume_unit,

                work_output_unit=work_output_unit,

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


        work_si = (
            (
                p2 * v2
            )
            -
            (
                p1 * v1
            )
        ) / (
            1 - exponent
        )


        work = unit_system.from_si(
            work_si,
            "energy",
            work_output_unit,
        )


        return {

            "work":
                work,

            "work_unit":
                work_output_unit,

            "work_si":
                work_si,

            "pressure_final_si":
                p2,

            "formula":
                "W = (P2V2 - P1V1)/(1-n)",

        }
