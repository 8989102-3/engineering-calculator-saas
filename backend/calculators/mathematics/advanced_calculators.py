"""
Phase 7 Advanced Mathematics calculator adapters.
"""

from backend.calculators.classical_mechanics.registry_adapter import (
    FunctionCalculator,
)

from backend.calculators.mathematics.advanced import (
    is_close,
    clamp,
    signum,
    gamma,
    log_gamma,
    beta,
    double_factorial,
    fibonacci,
    rising_factorial,
    falling_factorial,
    hyperbolic_sine,
    hyperbolic_cosine,
    hyperbolic_tangent,
    inverse_hyperbolic_sine,
    inverse_hyperbolic_cosine,
    inverse_hyperbolic_tangent,
    error_function,
    complementary_error_function,
    logarithm_base_10,
    logarithm_base_2,
    natural_log_one_plus,
    exponential_minus_one,
    degrees_sine,
    degrees_cosine,
    degrees_tangent,
    sinc,
    evaluate_polynomial_horner,
    linear_interpolation,
    lagrange_interpolation,
    geometric_series_sum,
    infinite_geometric_series_sum,
    exponential_taylor,
    sine_taylor,
    cosine_taylor,
    nth_root,
    cube_root,
    logistic,
    softplus,
)


CALCULATORS = [

    (
        "mathematics-gamma",
        "Gamma Function",
        gamma,
    ),

    (
        "mathematics-log-gamma",
        "Log Gamma",
        log_gamma,
    ),

    (
        "mathematics-beta",
        "Beta Function",
        beta,
    ),

    (
        "mathematics-double-factorial",
        "Double Factorial",
        double_factorial,
    ),

    (
        "mathematics-fibonacci",
        "Fibonacci",
        fibonacci,
    ),

    (
        "mathematics-rising-factorial",
        "Rising Factorial",
        rising_factorial,
    ),

    (
        "mathematics-falling-factorial",
        "Falling Factorial",
        falling_factorial,
    ),

    (
        "mathematics-hyperbolic-sine",
        "Hyperbolic Sine",
        hyperbolic_sine,
    ),

    (
        "mathematics-hyperbolic-cosine",
        "Hyperbolic Cosine",
        hyperbolic_cosine,
    ),

    (
        "mathematics-hyperbolic-tangent",
        "Hyperbolic Tangent",
        hyperbolic_tangent,
    ),

    (
        "mathematics-inverse-hyperbolic-sine",
        "Inverse Hyperbolic Sine",
        inverse_hyperbolic_sine,
    ),

    (
        "mathematics-inverse-hyperbolic-cosine",
        "Inverse Hyperbolic Cosine",
        inverse_hyperbolic_cosine,
    ),

    (
        "mathematics-inverse-hyperbolic-tangent",
        "Inverse Hyperbolic Tangent",
        inverse_hyperbolic_tangent,
    ),

    (
        "mathematics-error-function",
        "Error Function",
        error_function,
    ),

    (
        "mathematics-complementary-error-function",
        "Complementary Error Function",
        complementary_error_function,
    ),

    (
        "mathematics-logarithm-base-10",
        "Logarithm Base 10",
        logarithm_base_10,
    ),

    (
        "mathematics-logarithm-base-2",
        "Logarithm Base 2",
        logarithm_base_2,
    ),

    (
        "mathematics-log-one-plus",
        "Log One Plus",
        natural_log_one_plus,
    ),

    (
        "mathematics-exp-one-minus",
        "Exponential Minus One",
        exponential_minus_one,
    ),

    (
        "mathematics-degree-sine",
        "Degree Sine",
        degrees_sine,
    ),

    (
        "mathematics-degree-cosine",
        "Degree Cosine",
        degrees_cosine,
    ),

    (
        "mathematics-degree-tangent",
        "Degree Tangent",
        degrees_tangent,
    ),

    (
        "mathematics-sinc",
        "Sinc",
        sinc,
    ),

    (
        "mathematics-polynomial-horner",
        "Polynomial Horner Evaluation",
        evaluate_polynomial_horner,
    ),

    (
        "mathematics-linear-interpolation",
        "Linear Interpolation",
        linear_interpolation,
    ),

    (
        "mathematics-lagrange-interpolation",
        "Lagrange Interpolation",
        lagrange_interpolation,
    ),

    (
        "mathematics-geometric-series-finite",
        "Finite Geometric Series",
        geometric_series_sum,
    ),

    (
        "mathematics-geometric-series-infinite",
        "Infinite Geometric Series",
        infinite_geometric_series_sum,
    ),

    (
        "mathematics-exponential-taylor",
        "Exponential Taylor Series",
        exponential_taylor,
    ),

    (
        "mathematics-sine-taylor",
        "Sine Taylor Series",
        sine_taylor,
    ),

    (
        "mathematics-cosine-taylor",
        "Cosine Taylor Series",
        cosine_taylor,
    ),

    (
        "mathematics-nth-root",
        "Nth Root",
        nth_root,
    ),

    (
        "mathematics-cube-root-advanced",
        "Advanced Cube Root",
        cube_root,
    ),

    (
        "mathematics-logistic",
        "Logistic Function",
        logistic,
    ),

    (
        "mathematics-softplus",
        "Softplus",
        softplus,
    ),
]


def register_advanced_calculators(
    registry,
):

    registered = []

    for (
        calculator_id,
        name,
        function,
    ) in CALCULATORS:

        calculator = FunctionCalculator(
            calculator_id,
            name,
            "Mathematics",
            (
                "Mathematics — Advanced "
                "Mathematics: "
                + name
                + "."
            ),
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
