"""
REGALIA Mathematics Foundation
Phase 7 — Advanced Mathematics.

Reusable special functions, numerical utilities, interpolation,
series, numerical differentiation helpers, and numerical
approximation primitives.

This module is intended to become the final general-purpose
mathematics foundation used throughout REGALIA physics and
engineering calculators.
"""

import math


# ============================================================
# MACHINE / NUMERICAL UTILITIES
# ============================================================

def is_close(
    a: float,
    b: float,
    tolerance: float = 1e-9,
) -> bool:

    if tolerance < 0:
        raise ValueError(
            "Tolerance must be non-negative."
        )

    return abs(a - b) <= tolerance


def clamp(
    value: float,
    minimum: float,
    maximum: float,
) -> float:

    if minimum > maximum:
        raise ValueError(
            "Minimum cannot exceed maximum."
        )

    return max(
        minimum,
        min(maximum, value),
    )


def signum(
    value: float,
) -> int:

    if value > 0:
        return 1

    if value < 0:
        return -1

    return 0


# ============================================================
# FACTORIAL / GAMMA / BETA
# ============================================================

def gamma(
    value: float,
) -> float:

    return math.gamma(
        value
    )


def log_gamma(
    value: float,
) -> float:

    return math.lgamma(
        value
    )


def beta(
    a: float,
    b: float,
) -> float:

    if a <= 0 or b <= 0:
        raise ValueError(
            "Beta parameters must be positive."
        )

    return (
        math.gamma(a)
        * math.gamma(b)
        / math.gamma(a + b)
    )


# ============================================================
# DOUBLE FACTORIAL
# ============================================================

def double_factorial(
    n: int,
) -> int:

    if n < 0:
        raise ValueError(
            "n must be non-negative."
        )

    if int(n) != n:
        raise ValueError(
            "n must be an integer."
        )

    n = int(n)

    result = 1

    while n > 1:

        result *= n
        n -= 2

    return result


# ============================================================
# FIBONACCI
# ============================================================

def fibonacci(
    n: int,
) -> int:

    if n < 0:
        raise ValueError(
            "n must be non-negative."
        )

    if int(n) != n:
        raise ValueError(
            "n must be an integer."
        )

    n = int(n)

    a = 0
    b = 1

    for _ in range(n):

        a, b = (
            b,
            a + b,
        )

    return a


# ============================================================
# FACTORIAL-LIKE PRODUCTS
# ============================================================

def rising_factorial(
    x: float,
    n: int,
) -> float:

    if n < 0:
        raise ValueError(
            "n must be non-negative."
        )

    result = 1.0

    for k in range(n):

        result *= (
            x + k
        )

    return result


def falling_factorial(
    x: float,
    n: int,
) -> float:

    if n < 0:
        raise ValueError(
            "n must be non-negative."
        )

    result = 1.0

    for k in range(n):

        result *= (
            x - k
        )

    return result


# ============================================================
# HYPERBOLIC FUNCTIONS
# ============================================================

def hyperbolic_sine(
    value: float,
) -> float:

    return math.sinh(
        value
    )


def hyperbolic_cosine(
    value: float,
) -> float:

    return math.cosh(
        value
    )


def hyperbolic_tangent(
    value: float,
) -> float:

    return math.tanh(
        value
    )


def inverse_hyperbolic_sine(
    value: float,
) -> float:

    return math.asinh(
        value
    )


def inverse_hyperbolic_cosine(
    value: float,
) -> float:

    if value < 1:
        raise ValueError(
            "acosh requires value >= 1."
        )

    return math.acosh(
        value
    )


def inverse_hyperbolic_tangent(
    value: float,
) -> float:

    if value <= -1 or value >= 1:
        raise ValueError(
            "atanh requires -1 < value < 1."
        )

    return math.atanh(
        value
    )


# ============================================================
# ERROR FUNCTIONS
# ============================================================

def error_function(
    value: float,
) -> float:

    return math.erf(
        value
    )


def complementary_error_function(
    value: float,
) -> float:

    return math.erfc(
        value
    )


# ============================================================
# LOGARITHMS
# ============================================================

def logarithm_base_10(
    value: float,
) -> float:

    if value <= 0:
        raise ValueError(
            "Logarithm requires value > 0."
        )

    return math.log10(
        value
    )


def logarithm_base_2(
    value: float,
) -> float:

    if value <= 0:
        raise ValueError(
            "Logarithm requires value > 0."
        )

    return math.log2(
        value
    )


def natural_log_one_plus(
    value: float,
) -> float:

    if value <= -1:
        raise ValueError(
            "log1p requires value > -1."
        )

    return math.log1p(
        value
    )


def exponential_minus_one(
    value: float,
) -> float:

    return math.expm1(
        value
    )


# ============================================================
# ANGLE / PERIODIC UTILITIES
# ============================================================

def degrees_sine(
    angle_degrees: float,
) -> float:

    return math.sin(
        math.radians(
            angle_degrees
        )
    )


def degrees_cosine(
    angle_degrees: float,
) -> float:

    return math.cos(
        math.radians(
            angle_degrees
        )
    )


def degrees_tangent(
    angle_degrees: float,
) -> float:

    return math.tan(
        math.radians(
            angle_degrees
        )
    )


def sinc(
    value: float,
) -> float:

    if value == 0:
        return 1.0

    return (
        math.sin(value)
        / value
    )


# ============================================================
# POLYNOMIAL EVALUATION
# ============================================================

def evaluate_polynomial_horner(
    coefficients,
    x: float,
) -> float:

    if not coefficients:
        raise ValueError(
            "At least one coefficient is required."
        )

    result = 0.0

    for coefficient in coefficients:

        result = (
            result * x
            + coefficient
        )

    return result


# ============================================================
# POLYNOMIAL ROOT — NEWTON METHOD
# ============================================================

def polynomial_root_newton(
    coefficients,
    initial_guess: float,
    tolerance: float = 1e-10,
    max_iterations: int = 100,
) -> float:

    if tolerance <= 0:
        raise ValueError(
            "Tolerance must be positive."
        )

    if max_iterations < 1:
        raise ValueError(
            "max_iterations must be positive."
        )

    x = float(
        initial_guess
    )

    derivative_coefficients = [
        coefficient
        * (
            len(coefficients)
            - index
            - 1
        )
        for index, coefficient
        in enumerate(
            coefficients[:-1]
        )
    ]

    for _ in range(
        max_iterations
    ):

        value = (
            evaluate_polynomial_horner(
                coefficients,
                x,
            )
        )

        derivative = (
            evaluate_polynomial_horner(
                derivative_coefficients,
                x,
            )
        )

        if abs(derivative) < 1e-15:

            raise ValueError(
                "Derivative became zero."
            )

        next_x = (
            x
            - value / derivative
        )

        if abs(
            next_x - x
        ) <= tolerance:

            return next_x

        x = next_x

    raise RuntimeError(
        "Newton polynomial root did not converge."
    )


# ============================================================
# LINEAR INTERPOLATION
# ============================================================

def linear_interpolation(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    x: float,
) -> float:

    if x1 == x2:

        raise ValueError(
            "Interpolation points must have different x values."
        )

    return (
        y1
        + (
            (x - x1)
            / (x2 - x1)
        )
        * (
            y2 - y1
        )
    )


# ============================================================
# LAGRANGE INTERPOLATION
# ============================================================

def lagrange_interpolation(
    x_values,
    y_values,
    x: float,
) -> float:

    if len(x_values) != len(y_values):

        raise ValueError(
            "x and y arrays must have equal length."
        )

    if not x_values:

        raise ValueError(
            "At least one interpolation point is required."
        )

    result = 0.0

    n = len(x_values)

    for i in range(n):

        term = y_values[i]

        for j in range(n):

            if i == j:
                continue

            denominator = (
                x_values[i]
                - x_values[j]
            )

            if denominator == 0:

                raise ValueError(
                    "Interpolation x values must be unique."
                )

            term *= (
                (x - x_values[j])
                / denominator
            )

        result += term

    return result


# ============================================================
# FINITE DIFFERENCE
# ============================================================

def forward_difference(
    f,
    x: float,
    step: float = 1e-5,
) -> float:

    if step <= 0:
        raise ValueError(
            "Step must be positive."
        )

    return (
        f(x + step)
        - f(x)
    ) / step


def backward_difference(
    f,
    x: float,
    step: float = 1e-5,
) -> float:

    if step <= 0:
        raise ValueError(
            "Step must be positive."
        )

    return (
        f(x)
        - f(x - step)
    ) / step


def central_difference(
    f,
    x: float,
    step: float = 1e-5,
) -> float:

    if step <= 0:
        raise ValueError(
            "Step must be positive."
        )

    return (
        f(x + step)
        - f(x - step)
    ) / (
        2 * step
    )


def second_central_difference(
    f,
    x: float,
    step: float = 1e-4,
) -> float:

    if step <= 0:
        raise ValueError(
            "Step must be positive."
        )

    return (
        f(x + step)
        - 2 * f(x)
        + f(x - step)
    ) / (
        step ** 2
    )


# ============================================================
# NUMERICAL INTEGRATION
# ============================================================

def midpoint_integration(
    f,
    lower: float,
    upper: float,
    intervals: int = 1000,
) -> float:

    if intervals < 1:
        raise ValueError(
            "Intervals must be positive."
        )

    width = (
        upper - lower
    ) / intervals

    total = 0.0

    for index in range(
        intervals
    ):

        midpoint = (
            lower
            + (
                index + 0.5
            ) * width
        )

        total += f(
            midpoint
        )

    return total * width


def romberg_like_integration(
    f,
    lower: float,
    upper: float,
    intervals: int = 1024,
) -> float:

    if intervals < 2:
        raise ValueError(
            "At least two intervals are required."
        )

    if intervals % 2 != 0:
        intervals += 1

    h = (
        upper - lower
    ) / intervals

    total = (
        f(lower)
        + f(upper)
    )

    for index in range(
        1,
        intervals,
    ):

        x = (
            lower
            + index * h
        )

        total += (
            4 * f(x)
            if index % 2 == 1
            else 2 * f(x)
        )

    return (
        total * h / 3
    )


# ============================================================
# GEOMETRIC SERIES
# ============================================================

def geometric_series_sum(
    first_term: float,
    ratio: float,
    terms: int,
) -> float:

    if terms < 0:
        raise ValueError(
            "Terms must be non-negative."
        )

    if terms == 0:
        return 0.0

    if ratio == 1:
        return (
            first_term * terms
        )

    return (
        first_term
        * (
            1 - ratio ** terms
        )
        / (
            1 - ratio
        )
    )


def infinite_geometric_series_sum(
    first_term: float,
    ratio: float,
) -> float:

    if abs(ratio) >= 1:

        raise ValueError(
            "Infinite geometric series converges only when |ratio| < 1."
        )

    return (
        first_term
        / (
            1 - ratio
        )
    )


# ============================================================
# TAYLOR SERIES
# ============================================================

def exponential_taylor(
    x: float,
    terms: int = 20,
) -> float:

    if terms < 1:
        raise ValueError(
            "terms must be positive."
        )

    total = 0.0
    term = 1.0

    for n in range(terms):

        if n > 0:
            term *= (
                x / n
            )

        total += term

    return total


def sine_taylor(
    x: float,
    terms: int = 20,
) -> float:

    if terms < 1:
        raise ValueError(
            "terms must be positive."
        )

    total = 0.0

    for n in range(terms):

        power = (
            2 * n + 1
        )

        total += (
            (-1) ** n
            * x ** power
            / math.factorial(power)
        )

    return total


def cosine_taylor(
    x: float,
    terms: int = 20,
) -> float:

    if terms < 1:
        raise ValueError(
            "terms must be positive."
        )

    total = 0.0

    for n in range(terms):

        power = (
            2 * n
        )

        total += (
            (-1) ** n
            * x ** power
            / math.factorial(power)
        )

    return total


# ============================================================
# ROOT / POWER UTILITIES
# ============================================================

def nth_root(
    value: float,
    n: int,
) -> float:

    if n <= 0:
        raise ValueError(
            "Root order must be positive."
        )

    if value < 0 and n % 2 == 0:

        raise ValueError(
            "Even root of negative value is not real."
        )

    if value < 0:

        return -(
            abs(value)
            ** (1 / n)
        )

    return value ** (
        1 / n
    )


def cube_root(
    value: float,
) -> float:

    return nth_root(
        value,
        3,
    )


# ============================================================
# LOGISTIC / SIGMOID
# ============================================================

def logistic(
    x: float,
) -> float:

    if x >= 0:

        z = math.exp(-x)

        return 1 / (
            1 + z
        )

    z = math.exp(x)

    return z / (
        1 + z
    )


# ============================================================
# SOFTPLUS
# ============================================================

def softplus(
    x: float,
) -> float:

    if x > 30:

        return x

    return math.log1p(
        math.exp(x)
    )


# ============================================================
# SIGNED POWER
# ============================================================

def signed_power(
    value: float,
    exponent: float,
) -> float:

    if value >= 0:

        return value ** exponent

    if float(exponent).is_integer():

        return value ** int(
            exponent
        )

    denominator = (
        exponent.denominator
        if hasattr(
            exponent,
            "denominator",
        )
        else None
    )

    if denominator and denominator % 2 == 1:

        return -(
            abs(value)
            ** exponent
        )

    raise ValueError(
        "Non-integer real powers of negative values are not real."
    )
