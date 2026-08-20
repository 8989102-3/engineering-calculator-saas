
"""
First-law thermodynamics.

Closed-system sign convention:

    ΔU = Q - W

Therefore:

    Q = ΔU + W

where:

    Q = heat added to system
    W = work done by system
    ΔU = change in internal energy
"""


from backend.core.calculator import Calculator
from backend.units import unit_system


class FirstLawCalculator(Calculator):

    id = "first-law-energy-balance"

    name = "First Law Energy Balance"

    category = "Thermodynamics"

    description = (
        "Calculate heat transfer from internal-energy "
        "change and work."
    )


    def calculate(
        self,
        internal_energy_change,
        work,
        energy_input_unit="J",
        energy_output_unit="J",
    ):

        delta_u = unit_system.to_si(
            internal_energy_change,
            "energy",
            energy_input_unit,
        )


        work_si = unit_system.to_si(
            work,
            "energy",
            energy_input_unit,
        )


        heat_si = (
            delta_u
            + work_si
        )


        heat = unit_system.from_si(
            heat_si,
            "energy",
            energy_output_unit,
        )


        return {

            "heat":
                heat,

            "heat_unit":
                energy_output_unit,

            "heat_si":
                heat_si,

            "internal_energy_change_si":
                delta_u,

            "work_si":
                work_si,

            "formula":
                "Q = ΔU + W",

        }


class InternalEnergyChangeCalculator(Calculator):

    id = "internal-energy-change"

    name = "Internal Energy Change"

    category = "Thermodynamics"

    description = (
        "Calculate ideal-gas internal-energy change "
        "from constant specific heat."
    )


    def calculate(
        self,
        mass,
        specific_heat,
        temperature_initial,
        temperature_final,
        mass_unit="kg",
        specific_heat_unit="J/kg*K",
        temperature_unit="K",
        energy_output_unit="J",
    ):

        if mass <= 0:

            raise ValueError(
                "Mass must be positive."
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


        # Specific heat is represented directly in
        # SI units because J/(kg*K) is already the
        # engineering SI basis.

        if specific_heat <= 0:

            raise ValueError(
                "Specific heat must be positive."
            )


        delta_u = (
            mass_si
            * specific_heat
            * delta_t
        )


        output = unit_system.from_si(
            delta_u,
            "energy",
            energy_output_unit,
        )


        return {

            "internal_energy_change":
                output,

            "internal_energy_change_unit":
                energy_output_unit,

            "internal_energy_change_si":
                delta_u,

            "temperature_change":
                delta_t,

            "formula":
                "ΔU = m cp ΔT",

        }
