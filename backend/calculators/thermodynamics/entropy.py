
import math

"""
Entropy and isentropic relations for ideal gases.

For an ideal gas with constant specific heats:

    Δs = cp ln(T2/T1) - R ln(P2/P1)

Equivalent form:

    Δs = cv ln(T2/T1) + R ln(V2/V1)

For an isentropic process:

    Δs = 0

and therefore:

    T2/T1 = (P2/P1)^((gamma-1)/gamma)

    P2/P1 = (V1/V2)^gamma

    T2/T1 = (V1/V2)^(gamma-1)
"""


from backend.core.calculator import Calculator
from backend.units import unit_system


class SpecificEntropyChangeCalculator(Calculator):

    id = "specific-entropy-change"

    name = "Specific Entropy Change"

    category = "Thermodynamics"

    description = (
        "Calculate ideal-gas specific entropy change "
        "using cp and R."
    )


    def calculate(
        self,
        specific_heat_cp,
        gas_constant,
        temperature_initial,
        temperature_final,
        pressure_initial,
        pressure_final,
        temperature_unit="K",
        pressure_unit="Pa",
        entropy_output_unit="J/(kg*K)",
    ):

        if specific_heat_cp <= 0:

            raise ValueError(
                "cp must be positive."
            )


        if gas_constant <= 0:

            raise ValueError(
                "Gas constant must be positive."
            )


        if pressure_initial <= 0:

            raise ValueError(
                "Initial pressure must be positive."
            )


        if pressure_final <= 0:

            raise ValueError(
                "Final pressure must be positive."
            )


        temperature_initial_si = (
            unit_system.to_si(
                temperature_initial,
                "temperature",
                temperature_unit,
            )
        )


        temperature_final_si = (
            unit_system.to_si(
                temperature_final,
                "temperature",
                temperature_unit,
            )
        )


        pressure_initial_si = (
            unit_system.to_si(
                pressure_initial,
                "pressure",
                pressure_unit,
            )
        )


        pressure_final_si = (
            unit_system.to_si(
                pressure_final,
                "pressure",
                pressure_unit,
            )
        )


        delta_s_si = (

            specific_heat_cp
            * math.log(
                temperature_final_si
                / temperature_initial_si
            )

            -

            gas_constant
            * math.log(
                pressure_final_si
                / pressure_initial_si
            )

        )


        delta_s = unit_system.from_si(
            delta_s_si,
            "specific_entropy",
            entropy_output_unit,
        )


        return {

            "specific_entropy_change":
                delta_s,

            "specific_entropy_change_unit":
                entropy_output_unit,

            "specific_entropy_change_si":
                delta_s_si,

            "formula":
                "Δs = cp ln(T2/T1) - R ln(P2/P1)",

        }


class IsentropicPressureTemperatureCalculator(
    Calculator
):

    id = "isentropic-pressure-temperature"

    name = "Isentropic Pressure-Temperature Relation"

    category = "Thermodynamics"

    description = (
        "Calculate pressure from temperature for "
        "an isentropic ideal-gas process."
    )


    def calculate(
        self,
        pressure_initial,
        temperature_initial,
        temperature_final,
        gamma,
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


        if gamma <= 1:

            raise ValueError(
                "gamma must be greater than 1."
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


        exponent = (
            gamma
            / (gamma - 1)
        )


        p2 = (
            p1
            * (t2 / t1) ** exponent
        )


        output = unit_system.from_si(
            p2,
            "pressure",
            pressure_output_unit,
        )


        return {

            "pressure_final":
                output,

            "pressure_final_unit":
                pressure_output_unit,

            "pressure_final_si":
                p2,

            "formula":
                "P2/P1 = (T2/T1)^(gamma/(gamma-1))",

        }


class IsentropicPressureVolumeCalculator(
    Calculator
):

    id = "isentropic-pressure-volume"

    name = "Isentropic Pressure-Volume Relation"

    category = "Thermodynamics"

    description = (
        "Calculate pressure from volume for "
        "an isentropic ideal-gas process."
    )


    def calculate(
        self,
        pressure_initial,
        volume_initial,
        volume_final,
        gamma,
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


        if gamma <= 1:

            raise ValueError(
                "gamma must be greater than 1."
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
            * (v1 / v2) ** gamma
        )


        output = unit_system.from_si(
            p2,
            "pressure",
            pressure_output_unit,
        )


        return {

            "pressure_final":
                output,

            "pressure_final_unit":
                pressure_output_unit,

            "pressure_final_si":
                p2,

            "formula":
                "P1 V1^gamma = P2 V2^gamma",

        }


class IsentropicTemperatureVolumeCalculator(
    Calculator
):

    id = "isentropic-temperature-volume"

    name = "Isentropic Temperature-Volume Relation"

    category = "Thermodynamics"

    description = (
        "Calculate temperature from volume for "
        "an isentropic ideal-gas process."
    )


    def calculate(
        self,
        temperature_initial,
        volume_initial,
        volume_final,
        gamma,
        temperature_unit="K",
        volume_unit="m^3",
        temperature_output_unit="K",
    ):

        if temperature_initial <= 0:

            raise ValueError(
                "Initial temperature must be positive."
            )


        if volume_initial <= 0:

            raise ValueError(
                "Initial volume must be positive."
            )


        if volume_final <= 0:

            raise ValueError(
                "Final volume must be positive."
            )


        if gamma <= 1:

            raise ValueError(
                "gamma must be greater than 1."
            )


        t1 = unit_system.to_si(
            temperature_initial,
            "temperature",
            temperature_unit,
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


        t2 = (
            t1
            * (v1 / v2) ** (gamma - 1)
        )


        output = unit_system.from_si(
            t2,
            "temperature",
            temperature_output_unit,
        )


        return {

            "temperature_final":
                output,

            "temperature_final_unit":
                temperature_output_unit,

            "temperature_final_si":
                t2,

            "formula":
                "T2/T1 = (V1/V2)^(gamma-1)",

        }
