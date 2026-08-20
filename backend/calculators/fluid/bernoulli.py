
from backend.core.calculator import Calculator
from backend.units import unit_system


class BernoulliCalculator(Calculator):

    id = "bernoulli-equation"
    name = "Bernoulli Equation"
    category = "Fluid Mechanics"

    description = (
        "Calculate pressure at a second point "
        "using the Bernoulli equation."
    )

    GRAVITY = 9.80665

    def calculate(
        self,
        pressure_1,
        velocity_1,
        elevation_1,
        velocity_2,
        elevation_2,
        density,
        pressure_1_unit="Pa",
        velocity_1_unit="m/s",
        elevation_1_unit="m",
        velocity_2_unit="m/s",
        elevation_2_unit="m",
        density_unit="kg/m^3",
        pressure_output_unit="Pa",
    ):

        if density <= 0:
            raise ValueError(
                "density must be greater than zero."
            )

        density_si = unit_system.convert(
            density,
            "density",
            density_unit,
            "kg/m^3",
        )

        pressure_1_si = unit_system.convert(
            pressure_1,
            "pressure",
            pressure_1_unit,
            "Pa",
        )

        velocity_1_si = unit_system.convert(
            velocity_1,
            "velocity",
            velocity_1_unit,
            "m/s",
        )

        velocity_2_si = unit_system.convert(
            velocity_2,
            "velocity",
            velocity_2_unit,
            "m/s",
        )

        elevation_1_si = unit_system.convert(
            elevation_1,
            "length",
            elevation_1_unit,
            "m",
        )

        elevation_2_si = unit_system.convert(
            elevation_2,
            "length",
            elevation_2_unit,
            "m",
        )

        pressure_2_si = (
            pressure_1_si
            + density_si
            * self.GRAVITY
            * (elevation_1_si - elevation_2_si)
            + 0.5
            * density_si
            * (velocity_1_si ** 2 - velocity_2_si ** 2)
        )

        pressure_2 = unit_system.convert(
            pressure_2_si,
            "pressure",
            "Pa",
            pressure_output_unit,
        )

        return {
            "pressure_2": pressure_2,
            "pressure_2_unit": pressure_output_unit,
            "pressure_2_si": pressure_2_si,
            "formula": (
                "P2 = P1 + ρg(z1-z2) "
                "+ ρ(v1²-v2²)/2"
            ),
            "gravity": self.GRAVITY,
        }


def calculate_bernoulli(**kwargs):
    return BernoulliCalculator().calculate(**kwargs)
