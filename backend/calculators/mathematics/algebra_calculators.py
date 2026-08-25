"""
REGALIA Mathematics Foundation
Phase 2 — Algebra Calculator Adapters.

All functions are sourced from the shared Mathematics
foundation. No physics/engineering implementation is used
for these mathematical primitives.
"""

from backend.calculators.classical_mechanics.registry_adapter import (
    FunctionCalculator,
)

from backend.calculators.mathematics.algebra import (
    absolute_value,
    sign,
    reciprocal,
    percentage,
    ratio,
    proportion,
    solve_linear_equation,
    solve_quadratic_equation,
    evaluate_polynomial,
    polynomial_derivative,
    polynomial_integral,
    solve_linear_system_2x2,
    exponential,
    logarithm,
    arithmetic_sequence_term,
    arithmetic_series_sum,
    geometric_sequence_term,
    geometric_series_sum,
    cube_root,
)


CALCULATORS = [

    (
        "mathematics-absolute-value",
        "Absolute Value",
        absolute_value,
        "Absolute value of a number.",
    ),

    (
        "mathematics-sign",
        "Sign",
        sign,
        "Sign of a number.",
    ),

    (
        "mathematics-reciprocal",
        "Reciprocal",
        reciprocal,
        "Reciprocal of a number.",
    ),

    (
        "mathematics-percentage",
        "Percentage",
        percentage,
        "Calculate a percentage of a value.",
    ),

    (
        "mathematics-ratio",
        "Ratio",
        ratio,
        "Calculate a ratio.",
    ),

    (
        "mathematics-proportion",
        "Proportion",
        proportion,
        "Solve a direct proportion.",
    ),

    (
        "mathematics-linear-equation",
        "Linear Equation",
        solve_linear_equation,
        "Solve a*x + b = 0.",
    ),

    (
        "mathematics-quadratic-equation",
        "Quadratic Equation",
        solve_quadratic_equation,
        "Solve a*x² + b*x + c = 0.",
    ),

    (
        "mathematics-polynomial-evaluation",
        "Polynomial Evaluation",
        evaluate_polynomial,
        "Evaluate a polynomial at x.",
    ),

    (
        "mathematics-polynomial-derivative",
        "Polynomial Derivative",
        polynomial_derivative,
        "Calculate polynomial derivative coefficients.",
    ),

    (
        "mathematics-polynomial-integral",
        "Polynomial Integral",
        polynomial_integral,
        "Calculate polynomial integral coefficients.",
    ),

    (
        "mathematics-linear-system-2x2",
        "2x2 Linear System",
        solve_linear_system_2x2,
        "Solve a two-variable linear system.",
    ),

    (
        "mathematics-exponential",
        "Exponential",
        exponential,
        "Evaluate base raised to exponent.",
    ),

    (
        "mathematics-logarithm",
        "Logarithm",
        logarithm,
        "Calculate logarithm with arbitrary base.",
    ),

    (
        "mathematics-arithmetic-sequence-term",
        "Arithmetic Sequence Term",
        arithmetic_sequence_term,
        "Calculate the nth arithmetic sequence term.",
    ),

    (
        "mathematics-arithmetic-series-sum",
        "Arithmetic Series Sum",
        arithmetic_series_sum,
        "Calculate the sum of an arithmetic series.",
    ),

    (
        "mathematics-geometric-sequence-term",
        "Geometric Sequence Term",
        geometric_sequence_term,
        "Calculate the nth geometric sequence term.",
    ),

    (
        "mathematics-geometric-series-sum",
        "Geometric Series Sum",
        geometric_series_sum,
        "Calculate the sum of a geometric series.",
    ),

    (
        "mathematics-cube-root",
        "Cube Root",
        cube_root,
        "Calculate the real cube root.",
    ),
]


def register_algebra_calculators(
    registry,
):

    registered = []

    existing = {
        calculator.id
        for calculator in registry.all()
    }

    for (
        calculator_id,
        name,
        function,
        description,
    ) in CALCULATORS:

        if calculator_id in existing:
            continue

        registry.register(
            FunctionCalculator(
                calculator_id,
                name,
                "Mathematics",
                description,
                function,
            )
        )

        registered.append(
            calculator_id
        )

    return registered
