"""
Powers, roots, and absolute-value operations.
"""

import math


def power(
    base: float,
    exponent: float,
) -> float:

    return base ** exponent


def square(
    value: float,
) -> float:

    return value ** 2


def cube(
    value: float,
) -> float:

    return value ** 3


def square_root(
    value: float,
) -> float:

    if value < 0:
        raise ValueError(
            "Square root requires a non-negative value."
        )

    return math.sqrt(value)


def nth_root(
    value: float,
    degree: float,
) -> float:

    if degree == 0:
        raise ValueError(
            "Root degree cannot be zero."
        )

    if value < 0 and degree % 2 == 0:
        raise ValueError(
            "Even root of a negative value is not real."
        )

    if value < 0:
        return -((-value) ** (1 / degree))

    return value ** (1 / degree)


def absolute_value(
    value: float,
) -> float:

    return abs(value)


# ============================================================
# CUBE ROOT
# ============================================================

def cube_root(value):
    """
    Return the real cube root of value.

    Unlike value ** (1 / 3), this implementation correctly
    handles negative real values.

    Examples
    --------
    cube_root(8)  -> 2.0
    cube_root(27) -> 3.0
    cube_root(-8) -> -2.0
    """

    value = float(value)

    if value == 0.0:
        return 0.0

    if value < 0.0:
        return -((-value) ** (1.0 / 3.0))

    return value ** (1.0 / 3.0)

