"""
REGALIA Mathematics Foundation
Phase 2 — Algebra and Equation Solving.

These functions are deliberately implemented as a
standalone mathematical foundation so that physics and
engineering calculators can reuse them rather than
duplicating algebraic logic.
"""

import math


# ============================================================
# BASIC ALGEBRA
# ============================================================

def absolute_value(
    value: float,
) -> float:

    return abs(value)


def sign(
    value: float,
) -> int:

    if value > 0:
        return 1

    if value < 0:
        return -1

    return 0


def reciprocal(
    value: float,
) -> float:

    if value == 0:
        raise ZeroDivisionError(
            "Cannot calculate reciprocal of zero."
        )

    return 1 / value


def percentage(
    value: float,
    percent: float,
) -> float:

    return value * percent / 100


def ratio(
    a: float,
    b: float,
) -> float:

    if b == 0:
        raise ZeroDivisionError(
            "Ratio denominator cannot be zero."
        )

    return a / b


def proportion(
    a: float,
    b: float,
    c: float,
) -> float:

    if b == 0:
        raise ZeroDivisionError(
            "Proportion denominator cannot be zero."
        )

    return a * c / b


# ============================================================
# LINEAR EQUATIONS
# ============================================================

def solve_linear_equation(
    a: float,
    b: float,
) -> float:
    """
    Solve:

        a*x + b = 0

    Returns x.
    """

    if a == 0:

        if b == 0:
            raise ValueError(
                "Equation has infinitely many solutions."
            )

        raise ValueError(
            "Equation has no solution."
        )

    return -b / a


# ============================================================
# QUADRATIC EQUATIONS
# ============================================================

def solve_quadratic_equation(
    a: float,
    b: float,
    c: float,
) -> list[complex]:
    """
    Solve:

        a*x² + b*x + c = 0

    Returns both roots.
    """

    if a == 0:

        return [
            complex(
                solve_linear_equation(
                    b,
                    c,
                )
            )
        ]

    discriminant = (
        b * b
        - 4 * a * c
    )

    sqrt_discriminant = (
        complex(discriminant)
        ** 0.5
    )

    root_1 = (
        -b
        + sqrt_discriminant
    ) / (2 * a)

    root_2 = (
        -b
        - sqrt_discriminant
    ) / (2 * a)

    return [
        root_1,
        root_2,
    ]


# ============================================================
# POLYNOMIAL EVALUATION
# ============================================================

def evaluate_polynomial(
    coefficients: list[float],
    x: float,
) -> float:
    """
    Evaluate a polynomial using Horner's method.

    coefficients are ordered from highest power
    to constant term.

    Example:

        [2, 3, 1]

    represents:

        2x² + 3x + 1
    """

    if not coefficients:
        raise ValueError(
            "Polynomial coefficients cannot be empty."
        )

    result = 0.0

    for coefficient in coefficients:

        result = (
            result * x
            + coefficient
        )

    return result


# ============================================================
# POLYNOMIAL DERIVATIVE
# ============================================================

def polynomial_derivative(
    coefficients: list[float],
) -> list[float]:
    """
    Differentiate a polynomial.

    Example:

        [2, 3, 1]

    becomes:

        [4, 3]
    """

    if len(coefficients) <= 1:
        return [0.0]

    degree = len(coefficients) - 1

    return [
        coefficient * (
            degree - index
        )
        for index, coefficient
        in enumerate(
            coefficients[:-1]
        )
    ]


# ============================================================
# POLYNOMIAL INTEGRAL
# ============================================================

def polynomial_integral(
    coefficients: list[float],
    constant: float = 0.0,
) -> list[float]:
    """
    Integrate a polynomial.

    Returns coefficients ordered from highest
    power to constant term.
    """

    if not coefficients:
        raise ValueError(
            "Polynomial coefficients cannot be empty."
        )

    degree = len(coefficients)

    result = []

    for index, coefficient in enumerate(
        coefficients
    ):

        power = (
            degree - index
        )

        result.append(
            coefficient / power
        )

    result.append(
        constant
    )

    return result


# ============================================================
# 2 × 2 LINEAR SYSTEM
# ============================================================

def solve_linear_system_2x2(
    a11: float,
    a12: float,
    b1: float,
    a21: float,
    a22: float,
    b2: float,
) -> tuple[float, float]:
    """
    Solve:

        a11*x + a12*y = b1
        a21*x + a22*y = b2

    using Cramer's rule.
    """

    determinant = (
        a11 * a22
        - a12 * a21
    )

    if determinant == 0:

        raise ValueError(
            "The system has no unique solution."
        )

    determinant_x = (
        b1 * a22
        - a12 * b2
    )

    determinant_y = (
        a11 * b2
        - b1 * a21
    )

    x = (
        determinant_x
        / determinant
    )

    y = (
        determinant_y
        / determinant
    )

    return (
        x,
        y,
    )


# ============================================================
# EXPONENTIALS AND LOGARITHMS
# ============================================================

def exponential(
    base: float,
    exponent: float,
) -> float:

    return base ** exponent


def logarithm(
    value: float,
    base: float = math.e,
) -> float:

    if value <= 0:
        raise ValueError(
            "Logarithm argument must be positive."
        )

    if base <= 0 or base == 1:
        raise ValueError(
            "Logarithm base must be positive and "
            "different from 1."
        )

    return math.log(
        value,
        base,
    )


# ============================================================
# SEQUENCES
# ============================================================

def arithmetic_sequence_term(
    first: float,
    difference: float,
    n: int,
) -> float:

    if n < 1:
        raise ValueError(
            "Sequence index n must be >= 1."
        )

    return (
        first
        + (n - 1) * difference
    )


def arithmetic_series_sum(
    first: float,
    difference: float,
    n: int,
) -> float:

    if n < 1:
        raise ValueError(
            "Number of terms must be >= 1."
        )

    last = arithmetic_sequence_term(
        first,
        difference,
        n,
    )

    return (
        n
        * (first + last)
        / 2
    )


def geometric_sequence_term(
    first: float,
    ratio_value: float,
    n: int,
) -> float:

    if n < 1:
        raise ValueError(
            "Sequence index n must be >= 1."
        )

    return (
        first
        * ratio_value ** (n - 1)
    )


def geometric_series_sum(
    first: float,
    ratio_value: float,
    n: int,
) -> float:

    if n < 1:
        raise ValueError(
            "Number of terms must be >= 1."
        )

    if ratio_value == 1:

        return first * n

    return (
        first
        * (
            1
            - ratio_value ** n
        )
        / (
            1
            - ratio_value
        )
    )


# ============================================================
# ROOTS
# ============================================================

def cube_root(
    value: float,
) -> float:

    if value < 0:
        return -((-value) ** (1 / 3))

    return value ** (1 / 3)
