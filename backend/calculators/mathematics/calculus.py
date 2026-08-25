"""
REGALIA Mathematics Foundation
Phase 3 — Calculus and Numerical Methods.

This module provides reusable numerical calculus primitives
for mathematics, physics, and engineering calculators.

No external numerical/ML library is required.
"""

import math
from typing import Callable, Sequence


# ============================================================
# NUMERICAL DERIVATIVES
# ============================================================

def numerical_derivative(
    function: Callable[[float], float],
    x: float,
    h: float = 1e-5,
) -> float:
    """
    Central-difference first derivative:

        f'(x) ≈ [f(x+h) - f(x-h)] / (2h)
    """

    if h <= 0:
        raise ValueError(
            "Step size h must be positive."
        )

    return (
        function(x + h)
        - function(x - h)
    ) / (2 * h)


def second_derivative(
    function: Callable[[float], float],
    x: float,
    h: float = 1e-4,
) -> float:
    """
    Central-difference second derivative:

        f''(x) ≈
        [f(x+h) - 2f(x) + f(x-h)] / h²
    """

    if h <= 0:
        raise ValueError(
            "Step size h must be positive."
        )

    return (
        function(x + h)
        - 2 * function(x)
        + function(x - h)
    ) / (h * h)


# ============================================================
# NUMERICAL INTEGRATION
# ============================================================

def trapezoidal_integration(
    function: Callable[[float], float],
    lower: float,
    upper: float,
    intervals: int = 1000,
) -> float:
    """
    Composite trapezoidal rule.
    """

    if intervals <= 0:
        raise ValueError(
            "Number of intervals must be positive."
        )

    h = (
        upper - lower
    ) / intervals

    total = (
        0.5 * (
            function(lower)
            + function(upper)
        )
    )

    for index in range(
        1,
        intervals,
    ):

        x = (
            lower
            + index * h
        )

        total += function(x)

    return total * h


def simpson_integration(
    function: Callable[[float], float],
    lower: float,
    upper: float,
    intervals: int = 1000,
) -> float:
    """
    Composite Simpson's 1/3 rule.

    Simpson's rule requires an even number
    of intervals.
    """

    if intervals <= 0:
        raise ValueError(
            "Number of intervals must be positive."
        )

    if intervals % 2 != 0:
        raise ValueError(
            "Simpson integration requires an even "
            "number of intervals."
        )

    h = (
        upper - lower
    ) / intervals

    total = (
        function(lower)
        + function(upper)
    )

    for index in range(
        1,
        intervals,
    ):

        x = (
            lower
            + index * h
        )

        if index % 2 == 0:

            total += (
                2 * function(x)
            )

        else:

            total += (
                4 * function(x)
            )

    return (
        total * h / 3
    )


def numerical_integration(
    function: Callable[[float], float],
    lower: float,
    upper: float,
    intervals: int = 1000,
) -> float:
    """
    Canonical numerical integration entry point.

    Uses Simpson's rule.
    """

    return simpson_integration(
        function,
        lower,
        upper,
        intervals,
    )


# ============================================================
# NUMERICAL LIMIT
# ============================================================

def numerical_limit(
    function: Callable[[float], float],
    point: float,
    h: float = 1e-6,
) -> float:
    """
    Estimate a two-sided limit by averaging values
    immediately to the left and right of the point.

    The function itself is not evaluated exactly at
    the potentially singular point.
    """

    if h <= 0:
        raise ValueError(
            "Step size h must be positive."
        )

    left = function(
        point - h
    )

    right = function(
        point + h
    )

    return (
        left + right
    ) / 2


# ============================================================
# NEWTON-RAPHSON ROOT FINDING
# ============================================================

def newton_raphson(
    function: Callable[[float], float],
    initial_guess: float,
    derivative: Callable[[float], float] | None = None,
    tolerance: float = 1e-10,
    max_iterations: int = 100,
) -> float:
    """
    Newton-Raphson method.

    If derivative is omitted, the shared numerical
    derivative implementation is used.
    """

    if tolerance <= 0:
        raise ValueError(
            "Tolerance must be positive."
        )

    if max_iterations <= 0:
        raise ValueError(
            "Maximum iterations must be positive."
        )

    x = float(initial_guess)

    for _ in range(
        max_iterations
    ):

        value = function(x)

        if abs(value) <= tolerance:
            return x

        if derivative is None:

            slope = numerical_derivative(
                function,
                x,
            )

        else:

            slope = derivative(x)

        if abs(slope) < 1e-14:

            raise ValueError(
                "Derivative became too small "
                "during Newton-Raphson iteration."
            )

        next_x = (
            x - value / slope
        )

        if abs(
            next_x - x
        ) <= tolerance:

            return next_x

        x = next_x

    raise RuntimeError(
        "Newton-Raphson did not converge."
    )


# ============================================================
# BISECTION ROOT FINDING
# ============================================================

def bisection(
    function: Callable[[float], float],
    lower: float,
    upper: float,
    tolerance: float = 1e-10,
    max_iterations: int = 100,
) -> float:
    """
    Bisection root-finding method.

    Requires a sign change across the interval.
    """

    if tolerance <= 0:
        raise ValueError(
            "Tolerance must be positive."
        )

    if max_iterations <= 0:
        raise ValueError(
            "Maximum iterations must be positive."
        )

    if lower >= upper:
        raise ValueError(
            "Lower bound must be less than upper bound."
        )

    f_lower = function(lower)
    f_upper = function(upper)

    if abs(f_lower) <= tolerance:
        return lower

    if abs(f_upper) <= tolerance:
        return upper

    if f_lower * f_upper > 0:

        raise ValueError(
            "Bisection requires opposite signs "
            "at the interval endpoints."
        )

    left = lower
    right = upper

    for _ in range(
        max_iterations
    ):

        midpoint = (
            left + right
        ) / 2

        f_mid = function(
            midpoint
        )

        if (
            abs(f_mid)
            <= tolerance
        ):

            return midpoint

        if (
            abs(right - left)
            <= tolerance
        ):

            return midpoint

        if f_lower * f_mid < 0:

            right = midpoint
            f_upper = f_mid

        else:

            left = midpoint
            f_lower = f_mid

    return (
        left + right
    ) / 2


# ============================================================
# SECANT ROOT FINDING
# ============================================================

def secant(
    function: Callable[[float], float],
    x0: float,
    x1: float,
    tolerance: float = 1e-10,
    max_iterations: int = 100,
) -> float:
    """
    Secant root-finding method.
    """

    if tolerance <= 0:
        raise ValueError(
            "Tolerance must be positive."
        )

    if max_iterations <= 0:
        raise ValueError(
            "Maximum iterations must be positive."
        )

    f0 = function(x0)
    f1 = function(x1)

    for _ in range(
        max_iterations
    ):

        denominator = (
            f1 - f0
        )

        if abs(
            denominator
        ) < 1e-14:

            raise ValueError(
                "Secant denominator became too small."
            )

        x2 = (
            x1
            - f1 * (
                x1 - x0
            ) / denominator
        )

        if abs(
            x2 - x1
        ) <= tolerance:

            return x2

        f2 = function(x2)

        if abs(f2) <= tolerance:

            return x2

        x0 = x1
        f0 = f1

        x1 = x2
        f1 = f2

    raise RuntimeError(
        "Secant method did not converge."
    )


# ============================================================
# PARTIAL DERIVATIVES
# ============================================================

def partial_derivative(
    function: Callable[..., float],
    point: Sequence[float],
    variable_index: int,
    h: float = 1e-5,
) -> float:
    """
    Central-difference partial derivative of a
    multivariable scalar function.
    """

    if h <= 0:
        raise ValueError(
            "Step size h must be positive."
        )

    if (
        variable_index < 0
        or variable_index >= len(point)
    ):

        raise IndexError(
            "Variable index is out of range."
        )

    point_plus = list(point)
    point_minus = list(point)

    point_plus[
        variable_index
    ] += h

    point_minus[
        variable_index
    ] -= h

    return (
        function(
            *point_plus
        )
        - function(
            *point_minus
        )
    ) / (2 * h)


# ============================================================
# GRADIENT
# ============================================================

def gradient(
    function: Callable[..., float],
    point: Sequence[float],
    h: float = 1e-5,
) -> list[float]:
    """
    Numerical gradient of a scalar field.
    """

    return [
        partial_derivative(
            function,
            point,
            index,
            h,
        )
        for index in range(
            len(point)
        )
    ]


# ============================================================
# JACOBIAN
# ============================================================

def jacobian(
    functions: Sequence[
        Callable[..., float]
    ],
    point: Sequence[float],
    h: float = 1e-5,
) -> list[list[float]]:
    """
    Numerical Jacobian matrix.

    Rows correspond to output functions.
    Columns correspond to input variables.
    """

    return [
        [
            partial_derivative(
                function,
                point,
                variable_index,
                h,
            )
            for variable_index
            in range(
                len(point)
            )
        ]
        for function in functions
    ]


# ============================================================
# CURVATURE / SECOND-ORDER QUANTITY
# ============================================================

def second_partial_derivative(
    function: Callable[..., float],
    point: Sequence[float],
    variable_index: int,
    h: float = 1e-4,
) -> float:
    """
    Numerical second partial derivative with respect
    to one variable.
    """

    if h <= 0:
        raise ValueError(
            "Step size h must be positive."
        )

    if (
        variable_index < 0
        or variable_index >= len(point)
    ):

        raise IndexError(
            "Variable index is out of range."
        )

    center = list(point)
    plus = list(point)
    minus = list(point)

    plus[
        variable_index
    ] += h

    minus[
        variable_index
    ] -= h

    return (
        function(*plus)
        - 2 * function(*center)
        + function(*minus)
    ) / (h * h)


# ============================================================
# NUMERICAL HESSIAN
# ============================================================

def hessian(
    function: Callable[..., float],
    point: Sequence[float],
    h: float = 1e-4,
) -> list[list[float]]:
    """
    Numerical Hessian matrix.

    Diagonal terms use second partial derivatives.
    Mixed terms use a central four-point difference.
    """

    n = len(point)

    result = [
        [0.0 for _ in range(n)]
        for _ in range(n)
    ]

    for i in range(n):

        result[i][i] = (
            second_partial_derivative(
                function,
                point,
                i,
                h,
            )
        )

    for i in range(n):

        for j in range(
            i + 1,
            n,
        ):

            pp = list(point)
            pm = list(point)
            mp = list(point)
            mm = list(point)

            pp[i] += h
            pp[j] += h

            pm[i] += h
            pm[j] -= h

            mp[i] -= h
            mp[j] += h

            mm[i] -= h
            mm[j] -= h

            value = (
                function(*pp)
                - function(*pm)
                - function(*mp)
                + function(*mm)
            ) / (4 * h * h)

            result[i][j] = value
            result[j][i] = value

    return result
