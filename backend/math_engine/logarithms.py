"""
Logarithmic and exponential functions.
"""

import math


def natural_log(
    value: float,
) -> float:

    if value <= 0:
        raise ValueError(
            "Natural logarithm requires value > 0."
        )

    return math.log(value)


def common_log(
    value: float,
) -> float:

    if value <= 0:
        raise ValueError(
            "Common logarithm requires value > 0."
        )

    return math.log10(value)


def logarithm(
    value: float,
    base: float,
) -> float:

    if value <= 0:
        raise ValueError(
            "Logarithm argument must be positive."
        )

    if base <= 0 or base == 1:
        raise ValueError(
            "Logarithm base must be positive and not equal to 1."
        )

    return math.log(
        value,
        base,
    )


def exponential(
    value: float,
) -> float:

    return math.exp(value)
