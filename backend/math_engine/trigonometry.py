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

def arcsine(value):
    """
    Inverse sine in radians.
    """

    import math

    return math.asin(float(value))

def arccosine(value):
    """
    Inverse cosine in radians.
    """

    import math

    return math.acos(float(value))

def arctangent(value):
    """
    Inverse tangent in radians.
    """

    import math

    return math.atan(float(value))

def sinc(value):
    """
    Normalized sinc function:

        sinc(x) = sin(x) / x

    with sinc(0) = 1.
    """

    import math

    value = float(value)

    if value == 0.0:
        return 1.0

    return math.sin(value) / value

def sine(value):
    import math
    return math.sin(float(value))

def cosine(value):
    import math
    return math.cos(float(value))

def tangent(value):
    import math
    return math.tan(float(value))

def degree_sine(value):
    import math
    return math.sin(
        math.radians(float(value))
    )

def degree_cosine(value):
    import math
    return math.cos(
        math.radians(float(value))
    )

def degree_tangent(value):
    import math
    return math.tan(
        math.radians(float(value))
    )
