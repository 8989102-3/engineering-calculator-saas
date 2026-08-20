
"""
Pump Power Calculator

Hydraulic power:

    P_h = rho g Q H

Shaft/input power:

    P_shaft = rho g Q H / eta

where:

    rho = density
    g   = gravitational acceleration
    Q   = volumetric flow rate
    H   = pump head
    eta = pump efficiency
"""


from backend.core.calculator import Calculator
from backend.units import unit_system


class PumpPowerCalculator(Calculator):

    id = "pump-power"

    name = "Pump Power"

    category = "Fluid Mechanics"

    description = (
        "Calculate hydraulic and shaft power "
        "required by a pump."
    )


    GRAVITY = 9.80665


    def calculate(
        self,
        flow_rate,
        head,
        density,
        efficiency=1.0,
        flow_rate_unit="m^3/s",
        head_unit="m",
        density_unit="kg/m^3",
        power_output_unit="W",
    ):

        # ----------------------------------------------------
        # VALIDATION
        # ----------------------------------------------------

        if flow_rate <= 0:

            raise ValueError(
                "flow_rate must be greater than zero."
            )


        if head < 0:

            raise ValueError(
                "head cannot be negative."
            )


        if density <= 0:

            raise ValueError(
                "density must be greater than zero."
            )


        if efficiency <= 0 or efficiency > 1:

            raise ValueError(
                "efficiency must be greater than "
                "zero and less than or equal to one."
            )


        # ----------------------------------------------------
        # SI CONVERSION
        # ----------------------------------------------------

        flow_rate_si = unit_system.convert(
            flow_rate,
            "flow_rate",
            flow_rate_unit,
            "m^3/s",
        )


        head_si = unit_system.convert(
            head,
            "length",
            head_unit,
            "m",
        )


        density_si = unit_system.convert(
            density,
            "density",
            density_unit,
            "kg/m^3",
        )


        # ----------------------------------------------------
        # HYDRAULIC POWER
        # ----------------------------------------------------

        hydraulic_power_si = (

            density_si
            * self.GRAVITY
            * flow_rate_si
            * head_si

        )


        # ----------------------------------------------------
        # SHAFT POWER
        # ----------------------------------------------------

        shaft_power_si = (
            hydraulic_power_si
            / efficiency
        )


        hydraulic_power = unit_system.convert(
            hydraulic_power_si,
            "power",
            "W",
            power_output_unit,
        )


        shaft_power = unit_system.convert(
            shaft_power_si,
            "power",
            "W",
            power_output_unit,
        )


        return {

            "hydraulic_power":
                hydraulic_power,

            "shaft_power":
                shaft_power,

            "power_unit":
                power_output_unit,

            "hydraulic_power_si":
                hydraulic_power_si,

            "shaft_power_si":
                shaft_power_si,

            "efficiency":
                efficiency,

            "formula_hydraulic":
                "P_h = ρgQH",

            "formula_shaft":
                "P_shaft = ρgQH/η",

            "gravity":
                self.GRAVITY,

        }


def calculate_pump_power(**kwargs):

    return PumpPowerCalculator().calculate(
        **kwargs
    )
