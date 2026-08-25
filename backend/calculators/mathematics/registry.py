
"""
Regalia Mathematics calculator registry.

All calculators in this module delegate mathematical work to
backend.math_engine.
"""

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


CALCULATORS = [

    (
        "mathematics-addition",
        "Addition",
        addition,
        "Add two numbers.",
    ),

    (
        "mathematics-subtraction",
        "Subtraction",
        subtraction,
        "Subtract one number from another.",
    ),

    (
        "mathematics-multiplication",
        "Multiplication",
        multiplication,
        "Multiply two numbers.",
    ),

    (
        "mathematics-division",
        "Division",
        division,
        "Divide one number by another.",
    ),

    (
        "mathematics-sum-of-values",
        "Sum of Values",
        sum_of_values,
        "Calculate the sum of multiple values.",
    ),

    (
        "mathematics-product-of-values",
        "Product of Values",
        product_of_values,
        "Calculate the product of multiple values.",
    ),

    (
        "mathematics-power",
        "Power",
        power_calculation,
        "Raise a base to an exponent.",
    ),

    (
        "mathematics-square",
        "Square",
        square_calculation,
        "Calculate the square of a number.",
    ),

    (
        "mathematics-cube",
        "Cube",
        cube_calculation,
        "Calculate the cube of a number.",
    ),

    (
        "mathematics-square-root",
        "Square Root",
        square_root_calculation,
        "Calculate the square root of a number.",
    ),

    (
        "mathematics-nth-root",
        "Nth Root",
        nth_root_calculation,
        "Calculate an arbitrary root.",
    ),

    (
        "mathematics-absolute-value",
        "Absolute Value",
        absolute_value_calculation,
        "Calculate the absolute value.",
    ),

    (
        "mathematics-natural-logarithm",
        "Natural Logarithm",
        natural_log_calculation,
        "Calculate the natural logarithm.",
    ),

    (
        "mathematics-common-logarithm",
        "Common Logarithm",
        common_log_calculation,
        "Calculate the base-10 logarithm.",
    ),

    (
        "mathematics-logarithm",
        "Logarithm",
        logarithm_calculation,
        "Calculate a logarithm with an arbitrary base.",
    ),

    (
        "mathematics-exponential",
        "Exponential",
        exponential_calculation,
        "Calculate e raised to a value.",
    ),

    (
        "mathematics-sine",
        "Sine",
        sine,
        "Calculate the sine of an angle in radians.",
    ),

    (
        "mathematics-cosine",
        "Cosine",
        cosine,
        "Calculate the cosine of an angle in radians.",
    ),

    (
        "mathematics-tangent",
        "Tangent",
        tangent,
        "Calculate the tangent of an angle in radians.",
    ),

    (
        "mathematics-inverse-sine",
        "Inverse Sine",
        inverse_sine,
        "Calculate arcsine.",
    ),

    (
        "mathematics-inverse-cosine",
        "Inverse Cosine",
        inverse_cosine,
        "Calculate arccosine.",
    ),

    (
        "mathematics-inverse-tangent",
        "Inverse Tangent",
        inverse_tangent,
        "Calculate arctangent.",
    ),

    (
        "mathematics-atan2",
        "Two-Argument Arctangent",
        two_argument_arctangent,
        "Calculate atan2(y, x).",
    ),

    (
        "mathematics-degrees-to-radians",
        "Degrees to Radians",
        degrees_to_radians_calculation,
        "Convert degrees to radians.",
    ),

    (
        "mathematics-radians-to-degrees",
        "Radians to Degrees",
        radians_to_degrees_calculation,
        "Convert radians to degrees.",
    ),

    (
        "mathematics-hyperbolic-sine",
        "Hyperbolic Sine",
        hyperbolic_sine,
        "Calculate sinh(x).",
    ),

    (
        "mathematics-hyperbolic-cosine",
        "Hyperbolic Cosine",
        hyperbolic_cosine,
        "Calculate cosh(x).",
    ),

    (
        "mathematics-hyperbolic-tangent",
        "Hyperbolic Tangent",
        hyperbolic_tangent,
        "Calculate tanh(x).",
    ),

    (
        "mathematics-inverse-hyperbolic-sine",
        "Inverse Hyperbolic Sine",
        inverse_hyperbolic_sine,
        "Calculate asinh(x).",
    ),

    (
        "mathematics-inverse-hyperbolic-cosine",
        "Inverse Hyperbolic Cosine",
        inverse_hyperbolic_cosine,
        "Calculate acosh(x).",
    ),

    (
        "mathematics-inverse-hyperbolic-tangent",
        "Inverse Hyperbolic Tangent",
        inverse_hyperbolic_tangent,
        "Calculate atanh(x).",
    ),

    (
        "mathematics-vector-addition",
        "Vector Addition",
        vector_addition,
        "Add two vectors.",
    ),

    (
        "mathematics-vector-subtraction",
        "Vector Subtraction",
        vector_subtraction,
        "Subtract one vector from another.",
    ),

    (
        "mathematics-vector-scalar-multiplication",
        "Vector Scalar Multiplication",
        vector_scalar_multiplication,
        "Multiply a vector by a scalar.",
    ),

    (
        "mathematics-vector-dot-product",
        "Vector Dot Product",
        vector_dot_product,
        "Calculate the dot product of two vectors.",
    ),

    (
        "mathematics-vector-magnitude",
        "Vector Magnitude",
        vector_magnitude_calculation,
        "Calculate vector magnitude.",
    ),

    (
        "mathematics-unit-vector",
        "Unit Vector",
        unit_vector_calculation,
        "Calculate the unit vector.",
    ),

    (
        "mathematics-circle-area",
        "Circle Area",
        circle_area_calculation,
        "Calculate the area of a circle.",
    ),

    (
        "mathematics-circle-circumference",
        "Circle Circumference",
        circle_circumference_calculation,
        "Calculate circle circumference.",
    ),

    (
        "mathematics-rectangle-area",
        "Rectangle Area",
        rectangle_area_calculation,
        "Calculate rectangle area.",
    ),

    (
        "mathematics-triangle-area",
        "Triangle Area",
        triangle_area_calculation,
        "Calculate triangle area.",
    ),

    (
        "mathematics-sphere-volume",
        "Sphere Volume",
        sphere_volume_calculation,
        "Calculate sphere volume.",
    ),

    (
        "mathematics-sphere-surface-area",
        "Sphere Surface Area",
        sphere_surface_area_calculation,
        "Calculate sphere surface area.",
    ),
]
