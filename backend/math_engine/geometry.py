"""
Basic mathematical geometry.
"""

import math


def circle_area(
    radius: float,
) -> float:

    if radius < 0:
        raise ValueError(
            "Radius cannot be negative."
        )

    return math.pi * radius ** 2


def circle_circumference(
    radius: float,
) -> float:

    if radius < 0:
        raise ValueError(
            "Radius cannot be negative."
        )

    return 2 * math.pi * radius


def rectangle_area(
    length: float,
    width: float,
) -> float:

    return length * width


def triangle_area(
    base: float,
    height: float,
) -> float:

    return 0.5 * base * height


def sphere_volume(
    radius: float,
) -> float:

    if radius < 0:
        raise ValueError(
            "Radius cannot be negative."
        )

    return (
        4
        / 3
        * math.pi
        * radius ** 3
    )


def sphere_surface_area(
    radius: float,
) -> float:

    if radius < 0:
        raise ValueError(
            "Radius cannot be negative."
        )

    return (
        4
        * math.pi
        * radius ** 2
    )
