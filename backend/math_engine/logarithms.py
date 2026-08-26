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

def log10(value):
    """
    Base-10 logarithm.
    """

    import math

    value = float(value)

    if value <= 0:
        raise ValueError(
            "log10 requires a positive value."
        )

    return math.log10(value)

def log2(value):
    """
    Base-2 logarithm.
    """

    import math

    value = float(value)

    if value <= 0:
        raise ValueError(
            "log2 requires a positive value."
        )

    return math.log2(value)

def log1p(value):
    """
    Natural logarithm of (1 + value), evaluated accurately
    for values near zero.
    """

    import math

    if value <= -1:
        raise ValueError(
            "log1p requires value > -1."
        )

    return math.log1p(value)

def expm1(value):
    """
    exp(value) - 1, evaluated accurately for values near zero.
    """

    import math

    return math.expm1(value)
