"""
Phase 6 Linear Algebra calculator adapters.
"""

from backend.calculators.classical_mechanics.registry_adapter import (
    FunctionCalculator,
)

from backend.calculators.mathematics.linear_algebra import (
    vector_add,
    vector_subtract,
    scalar_multiply_vector,
    dot_product,
    vector_magnitude,
    unit_vector,
    vector_projection,
    vector_angle,
    cross_product_3d,
    matrix_add,
    matrix_subtract,
    scalar_multiply_matrix,
    transpose,
    matrix_multiply,
    matrix_vector_multiply,
    determinant,
    matrix_inverse,
    trace,
    matrix_rank,
    solve_linear_system,
    eigenvalues_2x2,
    frobenius_norm,
    vector_norm,
    outer_product,
)


CALCULATORS = [

    (
        "mathematics-vector-addition",
        "Vector Addition",
        vector_add,
    ),

    (
        "mathematics-vector-subtraction",
        "Vector Subtraction",
        vector_subtract,
    ),

    (
        "mathematics-vector-scalar-multiplication",
        "Vector Scalar Multiplication",
        scalar_multiply_vector,
    ),

    (
        "mathematics-vector-dot-product",
        "Vector Dot Product",
        dot_product,
    ),

    (
        "mathematics-vector-magnitude",
        "Vector Magnitude",
        vector_magnitude,
    ),

    (
        "mathematics-unit-vector",
        "Unit Vector",
        unit_vector,
    ),

    (
        "mathematics-vector-projection",
        "Vector Projection",
        vector_projection,
    ),

    (
        "mathematics-vector-angle",
        "Vector Angle",
        vector_angle,
    ),

    (
        "mathematics-cross-product-3d",
        "3D Cross Product",
        cross_product_3d,
    ),

    (
        "mathematics-matrix-addition",
        "Matrix Addition",
        matrix_add,
    ),

    (
        "mathematics-matrix-subtraction",
        "Matrix Subtraction",
        matrix_subtract,
    ),

    (
        "mathematics-matrix-scalar-multiplication",
        "Matrix Scalar Multiplication",
        scalar_multiply_matrix,
    ),

    (
        "mathematics-matrix-transpose",
        "Matrix Transpose",
        transpose,
    ),

    (
        "mathematics-matrix-multiplication",
        "Matrix Multiplication",
        matrix_multiply,
    ),

    (
        "mathematics-matrix-vector-multiplication",
        "Matrix Vector Multiplication",
        matrix_vector_multiply,
    ),

    (
        "mathematics-matrix-determinant",
        "Matrix Determinant",
        determinant,
    ),

    (
        "mathematics-matrix-inverse",
        "Matrix Inverse",
        matrix_inverse,
    ),

    (
        "mathematics-matrix-trace",
        "Matrix Trace",
        trace,
    ),

    (
        "mathematics-matrix-rank",
        "Matrix Rank",
        matrix_rank,
    ),

    (
        "mathematics-linear-system",
        "Linear System Solver",
        solve_linear_system,
    ),

    (
        "mathematics-eigenvalues-2x2",
        "2x2 Eigenvalues",
        eigenvalues_2x2,
    ),

    (
        "mathematics-frobenius-norm",
        "Frobenius Norm",
        frobenius_norm,
    ),

    (
        "mathematics-vector-norm",
        "Vector Norm",
        vector_norm,
    ),

    (
        "mathematics-outer-product",
        "Outer Product",
        outer_product,
    ),
]


def register_linear_algebra_calculators(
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
                "Mathematics — Linear Algebra: "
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
