
"""
Regalia Mathematics calculators.

These are user-facing calculator functions built entirely on
the shared backend.math_engine mathematical foundation.
"""

from backend.math_engine.api import (
    add,
    subtract,
    multiply,
    divide,
    sum_values,
    product_values,
    power,
    square,
    cube,
    square_root,
    nth_root,
    absolute_value,
    natural_log,
    common_log,
    logarithm,
    exponential,
    sin,
    cos,
    tan,
    asin,
    acos,
    atan,
    atan2,
    degrees_to_radians,
    radians_to_degrees,
    sinh,
    cosh,
    tanh,
    asinh,
    acosh,
    atanh,
    vector_add,
    vector_subtract,
    scalar_multiply,
    dot_product,
    vector_magnitude,
    unit_vector,
    circle_area,
    circle_circumference,
    rectangle_area,
    triangle_area,
    sphere_volume,
    sphere_surface_area,
)


# ============================================================
# ARITHMETIC
# ============================================================

def addition(
    a: float,
    b: float,
) -> float:

    return add(a, b)


def subtraction(
    a: float,
    b: float,
) -> float:

    return subtract(a, b)


def multiplication(
    a: float,
    b: float,
) -> float:

    return multiply(a, b)


def division(
    a: float,
    b: float,
) -> float:

    return divide(a, b)


def sum_of_values(
    *values: float,
) -> float:

    return sum_values(*values)


def product_of_values(
    *values: float,
) -> float:

    return product_values(*values)


# ============================================================
# POWERS AND ROOTS
# ============================================================

def power_calculation(
    base: float,
    exponent: float,
) -> float:

    return power(
        base,
        exponent,
    )


def square_calculation(
    value: float,
) -> float:

    return square(value)


def cube_calculation(
    value: float,
) -> float:

    return cube(value)


def square_root_calculation(
    value: float,
) -> float:

    return square_root(value)


def nth_root_calculation(
    value: float,
    degree: float,
) -> float:

    return nth_root(
        value,
        degree,
    )


def absolute_value_calculation(
    value: float,
) -> float:

    return absolute_value(value)


# ============================================================
# LOGARITHMS AND EXPONENTIALS
# ============================================================

def natural_log_calculation(
    value: float,
) -> float:

    return natural_log(value)


def common_log_calculation(
    value: float,
) -> float:

    return common_log(value)


def logarithm_calculation(
    value: float,
    base: float,
) -> float:

    return logarithm(
        value,
        base,
    )


def exponential_calculation(
    value: float,
) -> float:

    return exponential(value)


# ============================================================
# TRIGONOMETRY
# ============================================================

def sine(
    angle: float,
) -> float:

    return sin(angle)


def cosine(
    angle: float,
) -> float:

    return cos(angle)


def tangent(
    angle: float,
) -> float:

    return tan(angle)


def inverse_sine(
    value: float,
) -> float:

    return asin(value)


def inverse_cosine(
    value: float,
) -> float:

    return acos(value)


def inverse_tangent(
    value: float,
) -> float:

    return atan(value)


def two_argument_arctangent(
    y: float,
    x: float,
) -> float:

    return atan2(
        y,
        x,
    )


def degrees_to_radians_calculation(
    degrees: float,
) -> float:

    return degrees_to_radians(
        degrees
    )


def radians_to_degrees_calculation(
    radians: float,
) -> float:

    return radians_to_degrees(
        radians
    )


# ============================================================
# HYPERBOLIC FUNCTIONS
# ============================================================

def hyperbolic_sine(
    value: float,
) -> float:

    return sinh(value)


def hyperbolic_cosine(
    value: float,
) -> float:

    return cosh(value)


def hyperbolic_tangent(
    value: float,
) -> float:

    return tanh(value)


def inverse_hyperbolic_sine(
    value: float,
) -> float:

    return asinh(value)


def inverse_hyperbolic_cosine(
    value: float,
) -> float:

    return acosh(value)


def inverse_hyperbolic_tangent(
    value: float,
) -> float:

    return atanh(value)


# ============================================================
# VECTORS
# ============================================================

def vector_addition(
    a,
    b,
):

    return vector_add(
        a,
        b,
    )


def vector_subtraction(
    a,
    b,
):

    return vector_subtract(
        a,
        b,
    )


def vector_scalar_multiplication(
    scalar: float,
    vector,
):

    return scalar_multiply(
        scalar,
        vector,
    )


def vector_dot_product(
    a,
    b,
):

    return dot_product(
        a,
        b,
    )


def vector_magnitude_calculation(
    vector,
):

    return vector_magnitude(
        vector
    )


def unit_vector_calculation(
    vector,
):

    return unit_vector(
        vector
    )


# ============================================================
# GEOMETRY
# ============================================================

def circle_area_calculation(
    radius: float,
) -> float:

    return circle_area(radius)


def circle_circumference_calculation(
    radius: float,
) -> float:

    return circle_circumference(
        radius
    )


def rectangle_area_calculation(
    length: float,
    width: float,
) -> float:

    return rectangle_area(
        length,
        width,
    )


def triangle_area_calculation(
    base: float,
    height: float,
) -> float:

    return triangle_area(
        base,
        height,
    )


def sphere_volume_calculation(
    radius: float,
) -> float:

    return sphere_volume(radius)


def sphere_surface_area_calculation(
    radius: float,
) -> float:

    return sphere_surface_area(
        radius
    )
