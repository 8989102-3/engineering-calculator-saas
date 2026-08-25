"""
Calculator adapters for the Phase 3 calculus foundation.

The calculator interface accepts scalar parameters and
internally constructs the mathematical functions needed by
the shared calculus primitives.
"""

import math

from backend.calculators.classical_mechanics.registry_adapter import (
    FunctionCalculator,
)

from backend.calculators.mathematics.calculus import (
    numerical_derivative,
    second_derivative,
    trapezoidal_integration,
    simpson_integration,
    numerical_limit,
    newton_raphson,
    bisection,
    secant,
    partial_derivative,
    gradient,
    jacobian,
    hessian,
)


# ============================================================
# WRAPPER FUNCTIONS
# ============================================================

def derivative_of_quadratic(
    a: float,
    b: float,
    c: float,
    x: float,
) -> float:

    def function(value):
        return (
            a * value * value
            + b * value
            + c
        )

    return numerical_derivative(
        function,
        x,
    )


def second_derivative_of_quadratic(
    a: float,
    b: float,
    c: float,
    x: float,
) -> float:

    def function(value):
        return (
            a * value * value
            + b * value
            + c
        )

    return second_derivative(
        function,
        x,
    )


def integrate_polynomial(
    a: float,
    b: float,
    c: float,
    lower: float,
    upper: float,
) -> float:

    def function(value):
        return (
            a * value * value
            + b * value
            + c
        )

    return simpson_integration(
        function,
        lower,
        upper,
        1000,
    )


def integrate_sine(
    lower: float,
    upper: float,
) -> float:

    return simpson_integration(
        math.sin,
        lower,
        upper,
        1000,
    )


def limit_sine_over_x(
    point: float = 0.0,
) -> float:

    def function(value):

        if value == 0:
            return 1.0

        return (
            math.sin(value)
            / value
        )

    return numerical_limit(
        function,
        point,
    )


def solve_quadratic_root_newton(
    a: float,
    b: float,
    c: float,
    initial_guess: float,
) -> float:

    def function(value):
        return (
            a * value * value
            + b * value
            + c
        )

    return newton_raphson(
        function,
        initial_guess,
    )


def solve_quadratic_root_bisection(
    a: float,
    b: float,
    c: float,
    lower: float,
    upper: float,
) -> float:

    def function(value):
        return (
            a * value * value
            + b * value
            + c
        )

    return bisection(
        function,
        lower,
        upper,
    )


def solve_quadratic_root_secant(
    a: float,
    b: float,
    c: float,
    x0: float,
    x1: float,
) -> float:

    def function(value):
        return (
            a * value * value
            + b * value
            + c
        )

    return secant(
        function,
        x0,
        x1,
    )


def gradient_quadratic_2d(
    a: float,
    b: float,
    c: float,
    d: float,
    x: float,
    y: float,
) -> list[float]:

    def function(
        x_value,
        y_value,
    ):

        return (
            a * x_value * x_value
            + b * y_value * y_value
            + c * x_value * y_value
            + d
        )

    return gradient(
        function,
        [x, y],
    )


def jacobian_example_2d(
    x: float,
    y: float,
) -> list[list[float]]:

    def f1(
        x_value,
        y_value,
    ):

        return (
            x_value * x_value
            + y_value
        )

    def f2(
        x_value,
        y_value,
    ):

        return (
            x_value
            + y_value * y_value
        )

    return jacobian(
        [
            f1,
            f2,
        ],
        [x, y],
    )


def hessian_quadratic_2d(
    a: float,
    b: float,
    c: float,
    x: float,
    y: float,
) -> list[list[float]]:

    def function(
        x_value,
        y_value,
    ):

        return (
            a * x_value * x_value
            + b * y_value * y_value
            + c * x_value * y_value
        )

    return hessian(
        function,
        [x, y],
    )


# ============================================================
# CALCULATOR DEFINITIONS
# ============================================================

CALCULATORS = [

    (
        "mathematics-numerical-derivative",
        "Numerical Derivative",
        derivative_of_quadratic,
        "Numerical derivative of a quadratic function.",
    ),

    (
        "mathematics-second-derivative",
        "Second Derivative",
        second_derivative_of_quadratic,
        "Numerical second derivative of a quadratic.",
    ),

    (
        "mathematics-polynomial-integration",
        "Polynomial Integration",
        integrate_polynomial,
        "Numerically integrate a quadratic polynomial.",
    ),

    (
        "mathematics-sine-integration",
        "Sine Integration",
        integrate_sine,
        "Numerically integrate sin(x).",
    ),

    (
        "mathematics-sine-over-x-limit",
        "Sine Over X Limit",
        limit_sine_over_x,
        "Numerical limit of sin(x)/x.",
    ),

    (
        "mathematics-newton-raphson",
        "Newton-Raphson Root",
        solve_quadratic_root_newton,
        "Solve a quadratic root using Newton-Raphson.",
    ),

    (
        "mathematics-bisection-root",
        "Bisection Root",
        solve_quadratic_root_bisection,
        "Solve a quadratic root using bisection.",
    ),

    (
        "mathematics-secant-root",
        "Secant Root",
        solve_quadratic_root_secant,
        "Solve a quadratic root using the secant method.",
    ),

    (
        "mathematics-gradient-2d",
        "2D Gradient",
        gradient_quadratic_2d,
        "Calculate the numerical gradient of a 2D scalar field.",
    ),

    (
        "mathematics-jacobian-2d",
        "2D Jacobian",
        jacobian_example_2d,
        "Calculate a numerical 2D Jacobian.",
    ),

    (
        "mathematics-hessian-2d",
        "2D Hessian",
        hessian_quadratic_2d,
        "Calculate a numerical 2D Hessian.",
    ),
]


def register_calculus_calculators(
    registry,
):

    registered = []

    for (
        calculator_id,
        name,
        function,
        description,
    ) in CALCULATORS:

        calculator = FunctionCalculator(
            calculator_id,
            name,
            "Mathematics",
            description,
            function,
        )

        if calculator_id in registry._calculators:

            registry._calculators[
                calculator_id
            ] = calculator

        else:

            registry.register(
                calculator
            )

        registered.append(
            calculator_id
        )

    return registered
