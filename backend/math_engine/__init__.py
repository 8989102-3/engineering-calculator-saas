"""
Shared Mathematics Engine
=========================

Public API for the Engineering Calculator SaaS mathematics
foundation.

Physics and engineering modules should import mathematical
operations from this package instead of implementing duplicate
mathematical primitives.
"""

# ============================================================
# ARITHMETIC
# ============================================================

from .arithmetic import (
    add,
    subtract,
    multiply,
    divide,
)


# ============================================================
# POWERS / ROOTS
# ============================================================

from .powers_roots import (
    square,
    power,
    square_root,
    cube_root,
)


# ============================================================
# LOGARITHMS
# ============================================================

from .logarithms import (
    natural_log,
    logarithm,
    log10,
    log2,
    log1p,
)


# ============================================================
# TRIGONOMETRY
# ============================================================

from .trigonometry import (
    sine,
    cosine,
    tangent,
    arcsine,
    arccosine,
    arctangent,
    degrees_to_radians,
    radians_to_degrees,
)


# ============================================================
# HYPERBOLIC FUNCTIONS
# ============================================================

from .hyperbolic import (
    sinh,
    cosh,
    tanh,
    asinh,
    acosh,
    atanh,
)


# ============================================================
# GEOMETRY
# ============================================================

from .geometry import (
    circle_area,
    circle_circumference,
    sphere_volume,
    cylinder_volume,
    triangle_area,
    triangle_heron,
    hypotenuse,
    distance_2d,
    distance_3d,
)


# ============================================================
# VECTORS
# ============================================================

from .vectors import (
    vector_add,
    vector_subtract,
    scalar_vector,
    dot_product,
    vector_magnitude,
    unit_vector,
    vector_angle,
    cross_product,
    vector_projection,
    outer_product,
)


# ============================================================
# PUBLIC API
# ============================================================

__all__ = [

    # Arithmetic
    "add",
    "subtract",
    "multiply",
    "divide",

    # Powers / roots
    "square",
    "power",
    "square_root",
    "cube_root",

    # Logarithms
    "natural_log",
    "logarithm",
    "log10",
    "log2",
    "log1p",

    # Trigonometry
    "sine",
    "cosine",
    "tangent",
    "arcsine",
    "arccosine",
    "arctangent",
    "degrees_to_radians",
    "radians_to_degrees",

    # Hyperbolic
    "sinh",
    "cosh",
    "tanh",
    "asinh",
    "acosh",
    "atanh",

    # Geometry
    "circle_area",
    "circle_circumference",
    "sphere_volume",
    "cylinder_volume",
    "triangle_area",
    "triangle_heron",
    "hypotenuse",
    "distance_2d",
    "distance_3d",

    # Vectors
    "vector_add",
    "vector_subtract",
    "scalar_vector",
    "dot_product",
    "vector_magnitude",
    "unit_vector",
    "vector_angle",
    "cross_product",
    "vector_projection",
    "outer_product",
]
