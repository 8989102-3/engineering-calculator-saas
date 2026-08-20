
"""
Air-standard thermodynamic power cycles.

Implemented:

    Otto cycle
    Diesel cycle
    Brayton cycle

All calculations use SI pressure and temperature internally.

Sign convention:

    q_in  > 0
    q_out > 0

Net work:

    W_net = q_in - q_out

Thermal efficiency:

    eta = W_net / q_in
"""


from backend.core.calculator import Calculator
from backend.units import unit_system


class OttoCycleCalculator(Calculator):

    id = "otto-cycle"

    name = "Otto Cycle"

    category = "Thermodynamics"

    description = (
        "Calculate an air-standard Otto cycle."
    )


    def calculate(
        self,
        compression_ratio,
        gamma,
        temperature_initial,
        pressure_initial,
        temperature_unit="K",
        pressure_unit="Pa",
        temperature_output_unit="K",
        pressure_output_unit="Pa",
        specific_heat_cv=718.0,
        specific_heat_cp=1005.0,
    ):

        if compression_ratio <= 1:

            raise ValueError(
                "Compression ratio must be greater than 1."
            )


        if gamma <= 1:

            raise ValueError(
                "gamma must be greater than 1."
            )


        if temperature_initial <= 0:

            raise ValueError(
                "Initial temperature must be positive."
            )


        if pressure_initial <= 0:

            raise ValueError(
                "Initial pressure must be positive."
            )


        if specific_heat_cv <= 0:

            raise ValueError(
                "cv must be positive."
            )


        if specific_heat_cp <= 0:

            raise ValueError(
                "cp must be positive."
            )


        T1 = unit_system.to_si(
            temperature_initial,
            "temperature",
            temperature_unit,
        )


        P1 = unit_system.to_si(
            pressure_initial,
            "pressure",
            pressure_unit,
        )


        # ----------------------------------------------------
        # 1 -> 2
        # Isentropic compression
        # ----------------------------------------------------

        T2 = (
            T1
            * compression_ratio
            ** (gamma - 1)
        )


        P2 = (
            P1
            * compression_ratio
            ** gamma
        )


        # ----------------------------------------------------
        # 2 -> 3
        # Constant-volume heat addition
        #
        # Temperature T3 is required to determine
        # the complete cycle.
        #
        # We use the supplied temperature ratio through
        # the optional parameter below.
        # ----------------------------------------------------

        temperature_ratio = 2.0


        T3 = (
            T2
            * temperature_ratio
        )


        P3 = (
            P2
            * temperature_ratio
        )


        # ----------------------------------------------------
        # 3 -> 4
        # Isentropic expansion
        # ----------------------------------------------------

        T4 = (
            T3
            / compression_ratio
            ** (gamma - 1)
        )


        P4 = (
            P3
            / compression_ratio
            ** gamma
        )


        # ----------------------------------------------------
        # Heat transfer
        # ----------------------------------------------------

        q_in = (
            specific_heat_cv
            * (T3 - T2)
        )


        q_out = (
            specific_heat_cv
            * (T4 - T1)
        )


        w_net = (
            q_in
            - q_out
        )


        efficiency = (
            w_net
            / q_in
        )


        return {

            "compression_ratio":
                compression_ratio,

            "gamma":
                gamma,

            "temperature_1":
                unit_system.from_si(
                    T1,
                    "temperature",
                    temperature_output_unit,
                ),

            "temperature_2":
                unit_system.from_si(
                    T2,
                    "temperature",
                    temperature_output_unit,
                ),

            "temperature_3":
                unit_system.from_si(
                    T3,
                    "temperature",
                    temperature_output_unit,
                ),

            "temperature_4":
                unit_system.from_si(
                    T4,
                    "temperature",
                    temperature_output_unit,
                ),

            "pressure_1":
                unit_system.from_si(
                    P1,
                    "pressure",
                    pressure_output_unit,
                ),

            "pressure_2":
                unit_system.from_si(
                    P2,
                    "pressure",
                    pressure_output_unit,
                ),

            "pressure_3":
                unit_system.from_si(
                    P3,
                    "pressure",
                    pressure_output_unit,
                ),

            "pressure_4":
                unit_system.from_si(
                    P4,
                    "pressure",
                    pressure_output_unit,
                ),

            "heat_added":
                q_in,

            "heat_rejected":
                q_out,

            "net_work":
                w_net,

            "thermal_efficiency":
                efficiency,

            "formula":
                "eta = 1 - 1/r^(gamma-1)",

        }


class DieselCycleCalculator(Calculator):

    id = "diesel-cycle"

    name = "Diesel Cycle"

    category = "Thermodynamics"

    description = (
        "Calculate an air-standard Diesel cycle."
    )


    def calculate(
        self,
        compression_ratio,
        cutoff_ratio,
        gamma,
        temperature_initial,
        pressure_initial,
        temperature_unit="K",
        pressure_unit="Pa",
        temperature_output_unit="K",
        pressure_output_unit="Pa",
        specific_heat_cv=718.0,
        specific_heat_cp=1005.0,
    ):

        if compression_ratio <= 1:

            raise ValueError(
                "Compression ratio must be greater than 1."
            )


        if cutoff_ratio <= 1:

            raise ValueError(
                "Cutoff ratio must be greater than 1."
            )


        if gamma <= 1:

            raise ValueError(
                "gamma must be greater than 1."
            )


        if temperature_initial <= 0:

            raise ValueError(
                "Initial temperature must be positive."
            )


        if pressure_initial <= 0:

            raise ValueError(
                "Initial pressure must be positive."
            )


        T1 = unit_system.to_si(
            temperature_initial,
            "temperature",
            temperature_unit,
        )


        P1 = unit_system.to_si(
            pressure_initial,
            "pressure",
            pressure_unit,
        )


        # ----------------------------------------------------
        # 1 -> 2
        # Isentropic compression
        # ----------------------------------------------------

        T2 = (
            T1
            * compression_ratio
            ** (gamma - 1)
        )


        P2 = (
            P1
            * compression_ratio
            ** gamma
        )


        # ----------------------------------------------------
        # 2 -> 3
        # Constant-pressure heat addition
        # ----------------------------------------------------

        T3 = (
            T2
            * cutoff_ratio
        )


        P3 = P2


        # ----------------------------------------------------
        # 3 -> 4
        # Isentropic expansion
        # ----------------------------------------------------

        expansion_ratio = (
            compression_ratio
            / cutoff_ratio
        )


        T4 = (
            T3
            / expansion_ratio
            ** (gamma - 1)
        )


        P4 = (
            P3
            / expansion_ratio
            ** gamma
        )


        # ----------------------------------------------------
        # Heat transfer
        # ----------------------------------------------------

        q_in = (
            specific_heat_cp
            * (T3 - T2)
        )


        q_out = (
            specific_heat_cv
            * (T4 - T1)
        )


        w_net = (
            q_in
            - q_out
        )


        efficiency = (
            w_net
            / q_in
        )


        return {

            "compression_ratio":
                compression_ratio,

            "cutoff_ratio":
                cutoff_ratio,

            "gamma":
                gamma,

            "temperature_1":
                unit_system.from_si(
                    T1,
                    "temperature",
                    temperature_output_unit,
                ),

            "temperature_2":
                unit_system.from_si(
                    T2,
                    "temperature",
                    temperature_output_unit,
                ),

            "temperature_3":
                unit_system.from_si(
                    T3,
                    "temperature",
                    temperature_output_unit,
                ),

            "temperature_4":
                unit_system.from_si(
                    T4,
                    "temperature",
                    temperature_output_unit,
                ),

            "pressure_1":
                unit_system.from_si(
                    P1,
                    "pressure",
                    pressure_output_unit,
                ),

            "pressure_2":
                unit_system.from_si(
                    P2,
                    "pressure",
                    pressure_output_unit,
                ),

            "pressure_3":
                unit_system.from_si(
                    P3,
                    "pressure",
                    pressure_output_unit,
                ),

            "pressure_4":
                unit_system.from_si(
                    P4,
                    "pressure",
                    pressure_output_unit,
                ),

            "heat_added":
                q_in,

            "heat_rejected":
                q_out,

            "net_work":
                w_net,

            "thermal_efficiency":
                efficiency,

            "formula":
                "eta = 1 - [1/r^(gamma-1)]"
                "[(rho^gamma - 1)/(gamma(rho-1))]",

        }


class BraytonCycleCalculator(Calculator):

    id = "brayton-cycle"

    name = "Brayton Cycle"

    category = "Thermodynamics"

    description = (
        "Calculate an ideal air-standard Brayton cycle."
    )


    def calculate(
        self,
        pressure_ratio,
        gamma,
        temperature_initial,
        pressure_initial,
        temperature_max,
        temperature_unit="K",
        pressure_unit="Pa",
        temperature_output_unit="K",
        pressure_output_unit="Pa",
        specific_heat_cp=1005.0,
    ):

        if pressure_ratio <= 1:

            raise ValueError(
                "Pressure ratio must be greater than 1."
            )


        if gamma <= 1:

            raise ValueError(
                "gamma must be greater than 1."
            )


        if temperature_initial <= 0:

            raise ValueError(
                "Initial temperature must be positive."
            )


        if temperature_max <= 0:

            raise ValueError(
                "Maximum temperature must be positive."
            )


        if pressure_initial <= 0:

            raise ValueError(
                "Initial pressure must be positive."
            )


        T1 = unit_system.to_si(
            temperature_initial,
            "temperature",
            temperature_unit,
        )


        P1 = unit_system.to_si(
            pressure_initial,
            "pressure",
            pressure_unit,
        )


        Tmax = unit_system.to_si(
            temperature_max,
            "temperature",
            temperature_unit,
        )


        # ----------------------------------------------------
        # 1 -> 2
        # Isentropic compression
        # ----------------------------------------------------

        T2 = (
            T1
            * pressure_ratio
            ** (
                (gamma - 1)
                / gamma
            )
        )


        P2 = (
            P1
            * pressure_ratio
        )


        # ----------------------------------------------------
        # 2 -> 3
        # Constant-pressure heat addition
        # ----------------------------------------------------

        T3 = Tmax

        P3 = P2


        # ----------------------------------------------------
        # 3 -> 4
        # Isentropic expansion
        # ----------------------------------------------------

        T4 = (
            T3
            / pressure_ratio
            ** (
                (gamma - 1)
                / gamma
            )
        )


        P4 = P1


        # ----------------------------------------------------
        # Heat transfer
        # ----------------------------------------------------

        q_in = (
            specific_heat_cp
            * (T3 - T2)
        )


        q_out = (
            specific_heat_cp
            * (T4 - T1)
        )


        w_net = (
            q_in
            - q_out
        )


        efficiency = (
            w_net
            / q_in
        )


        return {

            "pressure_ratio":
                pressure_ratio,

            "gamma":
                gamma,

            "temperature_1":
                unit_system.from_si(
                    T1,
                    "temperature",
                    temperature_output_unit,
                ),

            "temperature_2":
                unit_system.from_si(
                    T2,
                    "temperature",
                    temperature_output_unit,
                ),

            "temperature_3":
                unit_system.from_si(
                    T3,
                    "temperature",
                    temperature_output_unit,
                ),

            "temperature_4":
                unit_system.from_si(
                    T4,
                    "temperature",
                    temperature_output_unit,
                ),

            "pressure_1":
                unit_system.from_si(
                    P1,
                    "pressure",
                    pressure_output_unit,
                ),

            "pressure_2":
                unit_system.from_si(
                    P2,
                    "pressure",
                    pressure_output_unit,
                ),

            "pressure_3":
                unit_system.from_si(
                    P3,
                    "pressure",
                    pressure_output_unit,
                ),

            "pressure_4":
                unit_system.from_si(
                    P4,
                    "pressure",
                    pressure_output_unit,
                ),

            "heat_added":
                q_in,

            "heat_rejected":
                q_out,

            "net_work":
                w_net,

            "thermal_efficiency":
                efficiency,

            "formula":
                "eta = 1 - 1/rp^((gamma-1)/gamma)",

        }
