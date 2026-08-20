
"""
Circular Pipe Geometry

Reusable mathematical functions for circular pipes.
"""

import math


def circular_area(diameter: float) -> float:
    """
    Calculate circular cross-sectional area.

    A = pi * D^2 / 4

    Parameters
    ----------
    diameter : float
        Diameter in metres.

    Returns
    -------
    float
        Area in m^2.
    """

    if diameter <= 0:
        raise ValueError(
            "diameter must be greater than zero."
        )

    return (
        math.pi
        * diameter ** 2
        / 4
    )


def diameter_from_area(area: float) -> float:
    """
    Calculate circular diameter from area.

    D = sqrt(4A/pi)
    """

    if area <= 0:
        raise ValueError(
            "area must be greater than zero."
        )

    return math.sqrt(
        4 * area / math.pi
    )
