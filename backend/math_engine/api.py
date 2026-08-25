"""
Stable public mathematical API.

Physics and engineering calculators should import mathematical
operations from this module rather than implementing duplicate
mathematical logic locally.
"""

from .arithmetic import (
    add,
    subtract,
    multiply,
    divide,
    sum_values,
    product_values,
)

from .powers_roots import (
    power,
    square,
    cube,
    square_root,
    nth_root,
    absolute_value,
)

from .logarithms import (
    natural_log,
    common_log,
    logarithm,
    exponential,
)

from .trigonometry import (
    sin,
    cos,
    tan,
    asin,
    acos,
    atan,
    atan2,
    degrees_to_radians,
    radians_to_degrees,
)

from .hyperbolic import (
    sinh,
    cosh,
    tanh,
    asinh,
    acosh,
    atanh,
)

from .vectors import (
    vector_add,
    vector_subtract,
    scalar_multiply,
    dot_product,
    vector_magnitude,
    unit_vector,
)

from .geometry import (
    circle_area,
    circle_circumference,
    rectangle_area,
    triangle_area,
    sphere_volume,
    sphere_surface_area,
)


__all__ = [
    "add",
    "subtract",
    "multiply",
    "divide",
    "sum_values",
    "product_values",
    "power",
    "square",
    "cube",
    "square_root",
    "nth_root",
    "absolute_value",
    "natural_log",
    "common_log",
    "logarithm",
    "exponential",
    "sin",
    "cos",
    "tan",
    "asin",
    "acos",
    "atan",
    "atan2",
    "degrees_to_radians",
    "radians_to_degrees",
    "sinh",
    "cosh",
    "tanh",
    "asinh",
    "acosh",
    "atanh",
    "vector_add",
    "vector_subtract",
    "scalar_multiply",
    "dot_product",
    "vector_magnitude",
    "unit_vector",
    "circle_area",
    "circle_circumference",
    "rectangle_area",
    "triangle_area",
    "sphere_volume",
    "sphere_surface_area",
]
