
"""
Reynolds Number Calculator

Physical equation:

    Re = rho * v * D / mu

where:

    rho = fluid density
    v   = mean flow velocity
    D   = characteristic length / pipe diameter
    mu  = dynamic viscosity

The calculator accepts values in engineering units and
converts them internally to SI units.
"""


from backend.core.calculator import Calculator
from backend.units import unit_system


class ReynoldsNumberCalculator(Calculator):

    id = "reynolds-number"

    name = "Reynolds Number"

    category = "Fluid Mechanics"

    description = (
        "Calculate Reynolds number from fluid density, "
        "velocity, characteristic length, and dynamic viscosity."
    )


    # ========================================================
    # UNIT DEFINITIONS
    # ========================================================

    input_units = {
        "density": {
            "quantity": "density",
            "default": "kg/m^3",
        },

        "velocity": {
            "quantity": "velocity",
            "default": "m/s",
        },

        "diameter": {
            "quantity": "length",
            "default": "m",
        },

        "dynamic_viscosity": {
            "quantity": "dynamic_viscosity",
            "default": "Pa*s",
        },
    }


    # ========================================================
    # CALCULATION
    # ========================================================

    def calculate(
        self,
        density: float,
        velocity: float,
        diameter: float,
        dynamic_viscosity: float,
        density_unit: str = "kg/m^3",
        velocity_unit: str = "m/s",
        diameter_unit: str = "m",
        dynamic_viscosity_unit: str = "Pa*s",
    ) -> dict:

        # ----------------------------------------------------
        # VALIDATE NUMERICAL INPUTS
        # ----------------------------------------------------

        values = {
            "density": density,
            "velocity": velocity,
            "diameter": diameter,
            "dynamic_viscosity": dynamic_viscosity,
        }

        for name, value in values.items():

            if not isinstance(value, (int, float)):

                raise TypeError(
                    f"{name} must be numeric."
                )

            if value <= 0:

                raise ValueError(
                    f"{name} must be greater than zero."
                )


        # ----------------------------------------------------
        # CONVERT EVERYTHING TO SI
        # ----------------------------------------------------

        density_si = unit_system.convert(
            value=density,
            quantity="density",
            from_unit=density_unit,
            to_unit="kg/m^3",
        )

        velocity_si = unit_system.convert(
            value=velocity,
            quantity="velocity",
            from_unit=velocity_unit,
            to_unit="m/s",
        )

        diameter_si = unit_system.convert(
            value=diameter,
            quantity="length",
            from_unit=diameter_unit,
            to_unit="m",
        )

        dynamic_viscosity_si = unit_system.convert(
            value=dynamic_viscosity,
            quantity="dynamic_viscosity",
            from_unit=dynamic_viscosity_unit,
            to_unit="Pa*s",
        )


        # ----------------------------------------------------
        # REYNOLDS NUMBER
        # ----------------------------------------------------

        reynolds_number = (
            density_si
            * velocity_si
            * diameter_si
            / dynamic_viscosity_si
        )


        # ----------------------------------------------------
        # FLOW REGIME
        # ----------------------------------------------------

        if reynolds_number < 2300:

            flow_regime = "Laminar"

        elif reynolds_number <= 4000:

            flow_regime = "Transitional"

        else:

            flow_regime = "Turbulent"


        # ----------------------------------------------------
        # RETURN RESULT
        # ----------------------------------------------------

        return {

            "reynolds_number": reynolds_number,

            "flow_regime": flow_regime,

            "formula": "Re = ρvD / μ",

            "inputs": {

                "density": density,
                "density_unit": density_unit,

                "velocity": velocity,
                "velocity_unit": velocity_unit,

                "diameter": diameter,
                "diameter_unit": diameter_unit,

                "dynamic_viscosity": dynamic_viscosity,
                "dynamic_viscosity_unit": (
                    dynamic_viscosity_unit
                ),
            },

            "si_values": {

                "density": density_si,
                "velocity": velocity_si,
                "diameter": diameter_si,
                "dynamic_viscosity": (
                    dynamic_viscosity_si
                ),
            },
        }


# ============================================================
# BACKWARD-COMPATIBILITY FUNCTION
# ============================================================

def calculate_reynolds_number(
    density: float,
    velocity: float,
    diameter: float,
    dynamic_viscosity: float,
) -> dict:

    calculator = ReynoldsNumberCalculator()

    return calculator.calculate(
        density=density,
        velocity=velocity,
        diameter=diameter,
        dynamic_viscosity=dynamic_viscosity,
    )
