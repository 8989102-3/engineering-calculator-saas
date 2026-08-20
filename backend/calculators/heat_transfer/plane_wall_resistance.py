
"""
Plane Wall Thermal Resistance

For conduction through a plane wall:

    R_cond = L / (k A)

Heat-transfer rate can then be written as:

    Q_dot = ΔT / R_cond
"""


from backend.core.calculator import Calculator
from backend.units import unit_system


class PlaneWallResistanceCalculator(Calculator):

    id = "plane-wall-thermal-resistance"

    name = "Plane Wall Thermal Resistance"

    category = "Heat Transfer"

    description = (
        "Calculate conductive thermal resistance "
        "of a plane wall."
    )


    def calculate(
        self,
        thermal_conductivity: float,
        area: float,
        thickness: float,
        area_unit: str = "m^2",
        thickness_unit: str = "m",
    ):

        if thermal_conductivity <= 0:

            raise ValueError(
                "thermal_conductivity must be greater than zero."
            )


        if area <= 0:

            raise ValueError(
                "area must be greater than zero."
            )


        if thickness <= 0:

            raise ValueError(
                "thickness must be greater than zero."
            )


        area_si = unit_system.convert(
            area,
            "area",
            area_unit,
            "m^2",
        )


        thickness_si = unit_system.convert(
            thickness,
            "length",
            thickness_unit,
            "m",
        )


        resistance = (
            thickness_si
            / (
                thermal_conductivity
                * area_si
            )
        )


        return {

            "thermal_resistance":
                resistance,

            "unit":
                "K/W",

            "formula":
                "R_cond = L/(kA)",

        }


def calculate_plane_wall_resistance(**kwargs):

    return PlaneWallResistanceCalculator().calculate(
        **kwargs
    )
