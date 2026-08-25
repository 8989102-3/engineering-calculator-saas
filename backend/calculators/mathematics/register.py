
"""
Registration of all Mathematics calculators.
"""

from backend.calculator_registry import registry

from backend.calculators.mathematics.registry_adapter import (
    FunctionCalculator,
)

from backend.calculators.mathematics.calculators import (
    addition,
    subtraction,
    multiplication,
    division,
    sum_of_values,
    product_of_values,
    power_calculation,
    square_calculation,
    cube_calculation,
    square_root_calculation,
    nth_root_calculation,
    absolute_value_calculation,
    natural_log_calculation,
    common_log_calculation,
    logarithm_calculation,
    exponential_calculation,
    sine,
    cosine,
    tangent,
    inverse_sine,
    inverse_cosine,
    inverse_tangent,
    two_argument_arctangent,
    degrees_to_radians_calculation,
    radians_to_degrees_calculation,
    hyperbolic_sine,
    hyperbolic_cosine,
    hyperbolic_tangent,
    inverse_hyperbolic_sine,
    inverse_hyperbolic_cosine,
    inverse_hyperbolic_tangent,
    vector_addition,
    vector_subtraction,
    vector_scalar_multiplication,
    vector_dot_product,
    vector_magnitude_calculation,
    unit_vector_calculation,
    circle_area_calculation,
    circle_circumference_calculation,
    rectangle_area_calculation,
    triangle_area_calculation,
    sphere_volume_calculation,
    sphere_surface_area_calculation,
)


_CALCULATORS = [

    ("mathematics-addition", "Addition", addition,
     "Mathematics — Arithmetic: Addition."),

    ("mathematics-subtraction", "Subtraction", subtraction,
     "Mathematics — Arithmetic: Subtraction."),

    ("mathematics-multiplication", "Multiplication", multiplication,
     "Mathematics — Arithmetic: Multiplication."),

    ("mathematics-division", "Division", division,
     "Mathematics — Arithmetic: Division."),

    ("mathematics-sum-of-values", "Sum of Values", sum_of_values,
     "Mathematics — Arithmetic: Sum of Values."),

    ("mathematics-product-of-values", "Product of Values",
     product_of_values,
     "Mathematics — Arithmetic: Product of Values."),

    ("mathematics-power", "Power", power_calculation,
     "Mathematics — Powers & Roots: Power."),

    ("mathematics-square", "Square", square_calculation,
     "Mathematics — Powers & Roots: Square."),

    ("mathematics-cube", "Cube", cube_calculation,
     "Mathematics — Powers & Roots: Cube."),

    ("mathematics-square-root", "Square Root",
     square_root_calculation,
     "Mathematics — Powers & Roots: Square Root."),

    ("mathematics-nth-root", "Nth Root",
     nth_root_calculation,
     "Mathematics — Powers & Roots: Nth Root."),

    ("mathematics-absolute-value", "Absolute Value",
     absolute_value_calculation,
     "Mathematics — Powers & Roots: Absolute Value."),

    ("mathematics-natural-logarithm", "Natural Logarithm",
     natural_log_calculation,
     "Mathematics — Logarithms: Natural Logarithm."),

    ("mathematics-common-logarithm", "Common Logarithm",
     common_log_calculation,
     "Mathematics — Logarithms: Common Logarithm."),

    ("mathematics-logarithm", "Logarithm",
     logarithm_calculation,
     "Mathematics — Logarithms: Logarithm."),

    ("mathematics-exponential", "Exponential",
     exponential_calculation,
     "Mathematics — Logarithms: Exponential."),

    ("mathematics-sine", "Sine", sine,
     "Mathematics — Trigonometry: Sine."),

    ("mathematics-cosine", "Cosine", cosine,
     "Mathematics — Trigonometry: Cosine."),

    ("mathematics-tangent", "Tangent", tangent,
     "Mathematics — Trigonometry: Tangent."),

    ("mathematics-inverse-sine", "Inverse Sine", inverse_sine,
     "Mathematics — Trigonometry: Inverse Sine."),

    ("mathematics-inverse-cosine", "Inverse Cosine", inverse_cosine,
     "Mathematics — Trigonometry: Inverse Cosine."),

    ("mathematics-inverse-tangent", "Inverse Tangent",
     inverse_tangent,
     "Mathematics — Trigonometry: Inverse Tangent."),

    ("mathematics-atan2", "Two-Argument Arctangent",
     two_argument_arctangent,
     "Mathematics — Trigonometry: atan2."),

    ("mathematics-degrees-to-radians", "Degrees to Radians",
     degrees_to_radians_calculation,
     "Mathematics — Trigonometry: Degrees to Radians."),

    ("mathematics-radians-to-degrees", "Radians to Degrees",
     radians_to_degrees_calculation,
     "Mathematics — Trigonometry: Radians to Degrees."),

    ("mathematics-hyperbolic-sine", "Hyperbolic Sine",
     hyperbolic_sine,
     "Mathematics — Hyperbolic: Sine."),

    ("mathematics-hyperbolic-cosine", "Hyperbolic Cosine",
     hyperbolic_cosine,
     "Mathematics — Hyperbolic: Cosine."),

    ("mathematics-hyperbolic-tangent", "Hyperbolic Tangent",
     hyperbolic_tangent,
     "Mathematics — Hyperbolic: Tangent."),

    ("mathematics-inverse-hyperbolic-sine",
     "Inverse Hyperbolic Sine",
     inverse_hyperbolic_sine,
     "Mathematics — Hyperbolic: Inverse Sine."),

    ("mathematics-inverse-hyperbolic-cosine",
     "Inverse Hyperbolic Cosine",
     inverse_hyperbolic_cosine,
     "Mathematics — Hyperbolic: Inverse Cosine."),

    ("mathematics-inverse-hyperbolic-tangent",
     "Inverse Hyperbolic Tangent",
     inverse_hyperbolic_tangent,
     "Mathematics — Hyperbolic: Inverse Tangent."),

    ("mathematics-vector-addition", "Vector Addition",
     vector_addition,
     "Mathematics — Vectors: Addition."),

    ("mathematics-vector-subtraction", "Vector Subtraction",
     vector_subtraction,
     "Mathematics — Vectors: Subtraction."),

    ("mathematics-vector-scalar-multiplication",
     "Vector Scalar Multiplication",
     vector_scalar_multiplication,
     "Mathematics — Vectors: Scalar Multiplication."),

    ("mathematics-vector-dot-product", "Vector Dot Product",
     vector_dot_product,
     "Mathematics — Vectors: Dot Product."),

    ("mathematics-vector-magnitude", "Vector Magnitude",
     vector_magnitude_calculation,
     "Mathematics — Vectors: Magnitude."),

    ("mathematics-unit-vector", "Unit Vector",
     unit_vector_calculation,
     "Mathematics — Vectors: Unit Vector."),

    ("mathematics-circle-area", "Circle Area",
     circle_area_calculation,
     "Mathematics — Geometry: Circle Area."),

    ("mathematics-circle-circumference", "Circle Circumference",
     circle_circumference_calculation,
     "Mathematics — Geometry: Circle Circumference."),

    ("mathematics-rectangle-area", "Rectangle Area",
     rectangle_area_calculation,
     "Mathematics — Geometry: Rectangle Area."),

    ("mathematics-triangle-area", "Triangle Area",
     triangle_area_calculation,
     "Mathematics — Geometry: Triangle Area."),

    ("mathematics-sphere-volume", "Sphere Volume",
     sphere_volume_calculation,
     "Mathematics — Geometry: Sphere Volume."),

    ("mathematics-sphere-surface-area", "Sphere Surface Area",
     sphere_surface_area_calculation,
     "Mathematics — Geometry: Sphere Surface Area."),
]


def register_mathematics_calculators(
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
    ) in _CALCULATORS:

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
