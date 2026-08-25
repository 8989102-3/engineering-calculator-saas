"""
Hyperbolic functions.
"""

import math


def sinh(
    value: float,
) -> float:

    return math.sinh(value)


def cosh(
    value: float,
) -> float:

    return math.cosh(value)


def tanh(
    value: float,
) -> float:

    return math.tanh(value)


def asinh(
    value: float,
) -> float:

    return math.asinh(value)


def acosh(
    value: float,
) -> float:

    if value < 1:
        raise ValueError(
            "acosh requires value >= 1."
        )

    return math.acosh(value)


def atanh(
    value: float,
) -> float:

    if value <= -1 or value >= 1:
        raise ValueError(
            "atanh requires -1 < value < 1."
        )

    return math.atanh(value)
