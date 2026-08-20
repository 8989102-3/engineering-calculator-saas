
"""
Thermodynamic property calculations.

For an ideal gas:

    dh = cp dT

    du = cv dT

and therefore:

    cp - cv = R

The specific-heat ratio is:

    gamma = cp / cv
"""


from backend.core.calculator import Calculator
from backend.units import unit_system


class EnthalpyChangeCalculator(Calculator):

    id = "enthalpy-change"

    name = "Enthalpy Change"

    category = "Thermodynamics"

    description = (
        "Calculate ideal-gas sensible enthalpy change "
        "using constant specific heat."
    )


    def calculate(
        self,
        mass,
        specific_heat_cp,
        temperature_initial,
        temperature_final,
        mass_unit="kg",
        temperature_unit="K",
        energy_output_unit="J",
    ):

        if mass <= 0:

            raise ValueError(
                "Mass must be positive."
            )


        if specific_heat_cp <= 0:

            raise ValueError(
                "Specific heat cp must be positive."
            )


        mass_si = unit_system.to_si(
            mass,
            "mass",
            mass_unit,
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


        delta_t = (
            temperature_final_si
            - temperature_initial_si
        )


        delta_h_si = (
            mass_si
            * specific_heat_cp
            * delta_t
        )


        delta_h = unit_system.from_si(
            delta_h_si,
            "energy",
            energy_output_unit,
        )


        return {

            "enthalpy_change":
                delta_h,

            "enthalpy_change_unit":
                energy_output_unit,

            "enthalpy_change_si":
                delta_h_si,

            "temperature_change":
                delta_t,

            "formula":
                "ΔH = m cp ΔT",

        }


class SpecificEnthalpyChangeCalculator(Calculator):

    id = "specific-enthalpy-change"

    name = "Specific Enthalpy Change"

    category = "Thermodynamics"

    description = (
        "Calculate ideal-gas specific enthalpy change."
    )


    def calculate(
        self,
        specific_heat_cp,
        temperature_initial,
        temperature_final,
        temperature_unit="K",
        energy_output_unit="J",
    ):

        if specific_heat_cp <= 0:

            raise ValueError(
                "Specific heat cp must be positive."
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


        delta_t = (
            temperature_final_si
            - temperature_initial_si
        )


        delta_h_si = (
            specific_heat_cp
            * delta_t
        )


        delta_h = unit_system.from_si(
            delta_h_si,
            "energy",
            energy_output_unit,
        )


        return {

            "specific_enthalpy_change":
                delta_h,

            "specific_enthalpy_change_unit":
                energy_output_unit,

            "specific_enthalpy_change_si":
                delta_h_si,

            "temperature_change":
                delta_t,

            "formula":
                "Δh = cp ΔT",

        }


class SpecificHeatRelationCalculator(Calculator):

    id = "specific-heat-relation"

    name = "Specific Heat Relation"

    category = "Thermodynamics"

    description = (
        "Calculate cp, cv, or gamma using the ideal-gas "
        "specific-heat relationships."
    )


    def calculate(
        self,
        gas_constant,
        cp=None,
        cv=None,
        gamma=None,
    ):

        if gas_constant <= 0:

            raise ValueError(
                "Gas constant must be positive."
            )


        supplied = sum(
            value is not None
            for value in (
                cp,
                cv,
                gamma,
            )
        )


        if supplied != 2:

            raise ValueError(
                "Provide exactly two of cp, cv, "
                "and gamma."
            )


        # ----------------------------------------------------
        # cp and cv supplied
        # ----------------------------------------------------

        if (
            cp is not None
            and cv is not None
        ):

            if cp <= 0 or cv <= 0:

                raise ValueError(
                    "cp and cv must be positive."
                )


            calculated_gamma = (
                cp / cv
            )


            expected_difference = (
                cp - cv
            )


            if abs(
                expected_difference
                - gas_constant
            ) > 1e-9:

                raise ValueError(
                    "cp - cv must equal the "
                    "specific gas constant."
                )


            return {

                "cp":
                    cp,

                "cv":
                    cv,

                "gamma":
                    calculated_gamma,

                "gas_constant":
                    gas_constant,

                "formula":
                    "cp - cv = R",

            }


        # ----------------------------------------------------
        # cp and gamma supplied
        # ----------------------------------------------------

        if (
            cp is not None
            and gamma is not None
        ):

            if cp <= 0 or gamma <= 1:

                raise ValueError(
                    "cp must be positive and "
                    "gamma must be greater than 1."
                )


            cv = (
                cp / gamma
            )


            calculated_r = (
                cp - cv
            )


            if abs(
                calculated_r
                - gas_constant
            ) > 1e-9:

                raise ValueError(
                    "cp - cv must equal R."
                )


            return {

                "cp":
                    cp,

                "cv":
                    cv,

                "gamma":
                    gamma,

                "gas_constant":
                    gas_constant,

                "formula":
                    "cp - cv = R",

            }


        # ----------------------------------------------------
        # cv and gamma supplied
        # ----------------------------------------------------

        if (
            cv is not None
            and gamma is not None
        ):

            if cv <= 0 or gamma <= 1:

                raise ValueError(
                    "cv must be positive and "
                    "gamma must be greater than 1."
                )


            cp = (
                gamma * cv
            )


            calculated_r = (
                cp - cv
            )


            if abs(
                calculated_r
                - gas_constant
            ) > 1e-9:

                raise ValueError(
                    "cp - cv must equal R."
                )


            return {

                "cp":
                    cp,

                "cv":
                    cv,

                "gamma":
                    gamma,

                "gas_constant":
                    gas_constant,

                "formula":
                    "cp - cv = R",

            }


        raise ValueError(
            "Invalid specific-heat inputs."
        )


class GammaCalculator(Calculator):

    id = "specific-heat-ratio"

    name = "Specific Heat Ratio"

    category = "Thermodynamics"

    description = (
        "Calculate the specific heat ratio gamma."
    )


    def calculate(
        self,
        cp,
        cv,
    ):

        if cp <= 0:

            raise ValueError(
                "cp must be positive."
            )


        if cv <= 0:

            raise ValueError(
                "cv must be positive."
            )


        if cp <= cv:

            raise ValueError(
                "cp must be greater than cv."
            )


        gamma = (
            cp / cv
        )


        return {

            "gamma":
                gamma,

            "cp":
                cp,

            "cv":
                cv,

            "formula":
                "gamma = cp/cv",

        }
