
"""
Convective Thermal Resistance

For convection:

    R_conv = 1 / (h A)

where:

    h = convective heat-transfer coefficient [W/m²/K]
    A = heat-transfer area [m²]

The resulting resistance has units:

    K/W
"""


def calculate_convection_resistance(
    heat_transfer_coefficient: float,
    area: float,
) -> float:

    if heat_transfer_coefficient <= 0:

        raise ValueError(
            "heat_transfer_coefficient must "
            "be greater than zero."
        )


    if area <= 0:

        raise ValueError(
            "area must be greater than zero."
        )


    return (
        1.0
        / (
            heat_transfer_coefficient
            * area
        )
    )
