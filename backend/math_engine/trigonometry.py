"""
Trigonometric operations.

Angles supplied to the public API are in radians.
"""

import math


def sin(
    angle: float,
) -> float:

    return math.sin(angle)


def cos(
    angle: float,
) -> float:

    return math.cos(angle)


def tan(
    angle: float,
) -> float:

    return math.tan(angle)


def asin(
    value: float,
) -> float:

    if value < -1 or value > 1:
        raise ValueError(
            "asin requires -1 <= value <= 1."
        )

    return math.asin(value)


def acos(
    value: float,
) -> float:

    if value < -1 or value > 1:
        raise ValueError(
            "acos requires -1 <= value <= 1."
        )

    return math.acos(value)


def atan(
    value: float,
) -> float:

    return math.atan(value)


def atan2(
    y: float,
    x: float,
) -> float:

    return math.atan2(
        y,
        x,
    )


def degrees_to_radians(
    degrees: float,
) -> float:

    return math.radians(degrees)


def radians_to_degrees(
    radians: float,
) -> float:

    return math.degrees(radians)
