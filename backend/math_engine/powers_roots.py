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
