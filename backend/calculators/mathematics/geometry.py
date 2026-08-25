"""
REGALIA Mathematics Foundation
Phase 4 — Geometry and Trigonometry.

Reusable mathematical primitives for:
    - geometry
    - trigonometry
    - physics
    - engineering

Angles are represented in radians internally unless a
function explicitly states degrees.
"""

import math


# ============================================================
# BASIC TRIGONOMETRY
# ============================================================

def sine(
    angle_radians: float,
) -> float:

    return math.sin(
        angle_radians
    )


def cosine(
    angle_radians: float,
) -> float:

    return math.cos(
        angle_radians
    )


def tangent(
    angle_radians: float,
) -> float:

    return math.tan(
        angle_radians
    )


def arcsine(
    value: float,
) -> float:

    if value < -1 or value > 1:
        raise ValueError(
            "arcsine input must be in [-1, 1]."
        )

    return math.asin(value)


def arccosine(
    value: float,
) -> float:

    if value < -1 or value > 1:
        raise ValueError(
            "arccosine input must be in [-1, 1]."
        )

    return math.acos(value)


def arctangent(
    value: float,
) -> float:

    return math.atan(value)


def arctangent2(
    y: float,
    x: float,
) -> float:

    return math.atan2(
        y,
        x,
    )


# ============================================================
# ANGLE CONVERSION
# ============================================================

def degrees_to_radians(
    degrees: float,
) -> float:

    return math.radians(
        degrees
    )


def radians_to_degrees(
    radians: float,
) -> float:

    return math.degrees(
        radians
    )


# ============================================================
# ANGLE NORMALIZATION
# ============================================================

def normalize_angle_radians(
    angle: float,
) -> float:

    return (
        angle
        % (2 * math.pi)
    )


def normalize_angle_degrees(
    angle: float,
) -> float:

    return (
        angle
        % 360
    )


# ============================================================
# PYTHAGOREAN GEOMETRY
# ============================================================

def hypotenuse(
    a: float,
    b: float,
) -> float:

    if a < 0 or b < 0:
        raise ValueError(
            "Triangle sides must be non-negative."
        )

    return math.hypot(
        a,
        b,
    )


def pythagorean_missing_side(
    hypotenuse_length: float,
    known_side: float,
) -> float:

    if hypotenuse_length < 0:
        raise ValueError(
            "Hypotenuse must be non-negative."
        )

    if known_side < 0:
        raise ValueError(
            "Known side must be non-negative."
        )

    if known_side > hypotenuse_length:
        raise ValueError(
            "Known side cannot exceed the hypotenuse."
        )

    return math.sqrt(
        hypotenuse_length ** 2
        - known_side ** 2
    )


# ============================================================
# TRIANGLE GEOMETRY
# ============================================================

def triangle_area_base_height(
    base: float,
    height: float,
) -> float:

    if base < 0 or height < 0:
        raise ValueError(
            "Base and height must be non-negative."
        )

    return (
        0.5
        * base
        * height
    )


def triangle_area_heron(
    side_a: float,
    side_b: float,
    side_c: float,
) -> float:

    if (
        side_a <= 0
        or side_b <= 0
        or side_c <= 0
    ):

        raise ValueError(
            "Triangle sides must be positive."
        )

    if (
        side_a + side_b <= side_c
        or side_a + side_c <= side_b
        or side_b + side_c <= side_a
    ):

        raise ValueError(
            "The supplied sides do not form a triangle."
        )

    semi_perimeter = (
        side_a
        + side_b
        + side_c
    ) / 2

    return math.sqrt(
        semi_perimeter
        * (
            semi_perimeter
            - side_a
        )
        * (
            semi_perimeter
            - side_b
        )
        * (
            semi_perimeter
            - side_c
        )
    )


def triangle_perimeter(
    side_a: float,
    side_b: float,
    side_c: float,
) -> float:

    if (
        side_a < 0
        or side_b < 0
        or side_c < 0
    ):

        raise ValueError(
            "Triangle sides must be non-negative."
        )

    return (
        side_a
        + side_b
        + side_c
    )


# ============================================================
# LAW OF COSINES
# ============================================================

def law_of_cosines_side(
    side_a: float,
    side_b: float,
    included_angle_radians: float,
) -> float:

    if side_a < 0 or side_b < 0:
        raise ValueError(
            "Sides must be non-negative."
        )

    return math.sqrt(
        side_a ** 2
        + side_b ** 2
        - 2
        * side_a
        * side_b
        * math.cos(
            included_angle_radians
        )
    )


def law_of_cosines_angle(
    side_a: float,
    side_b: float,
    opposite_side: float,
) -> float:

    if (
        side_a <= 0
        or side_b <= 0
        or opposite_side <= 0
    ):

        raise ValueError(
            "Triangle sides must be positive."
        )

    denominator = (
        2
        * side_a
        * side_b
    )

    value = (
        side_a ** 2
        + side_b ** 2
        - opposite_side ** 2
    ) / denominator

    value = max(
        -1.0,
        min(1.0, value),
    )

    return math.acos(value)


# ============================================================
# LAW OF SINES
# ============================================================

def law_of_sines_side(
    known_side: float,
    known_angle_radians: float,
    target_angle_radians: float,
) -> float:

    if known_side <= 0:
        raise ValueError(
            "Known side must be positive."
        )

    denominator = math.sin(
        known_angle_radians
    )

    if abs(denominator) < 1e-14:
        raise ValueError(
            "Known angle produces an invalid sine denominator."
        )

    return (
        known_side
        * math.sin(
            target_angle_radians
        )
        / denominator
    )


def law_of_sines_angle(
    known_side: float,
    known_angle_radians: float,
    target_side: float,
) -> float:

    if (
        known_side <= 0
        or target_side <= 0
    ):

        raise ValueError(
            "Sides must be positive."
        )

    value = (
        target_side
        * math.sin(
            known_angle_radians
        )
        / known_side
    )

    if value < -1 or value > 1:
        raise ValueError(
            "No valid triangle angle exists for these inputs."
        )

    return math.asin(value)


# ============================================================
# CIRCLE
# ============================================================

def circle_area(
    radius: float,
) -> float:

    if radius < 0:
        raise ValueError(
            "Radius must be non-negative."
        )

    return (
        math.pi
        * radius ** 2
    )


def circle_circumference(
    radius: float,
) -> float:

    if radius < 0:
        raise ValueError(
            "Radius must be non-negative."
        )

    return (
        2
        * math.pi
        * radius
    )


def circle_diameter(
    radius: float,
) -> float:

    if radius < 0:
        raise ValueError(
            "Radius must be non-negative."
        )

    return 2 * radius


# ============================================================
# SECTOR
# ============================================================

def circular_sector_area(
    radius: float,
    angle_radians: float,
) -> float:

    if radius < 0:
        raise ValueError(
            "Radius must be non-negative."
        )

    return (
        0.5
        * radius ** 2
        * angle_radians
    )


def circular_arc_length(
    radius: float,
    angle_radians: float,
) -> float:

    if radius < 0:
        raise ValueError(
            "Radius must be non-negative."
        )

    return (
        radius
        * angle_radians
    )


# ============================================================
# RECTANGLE / SQUARE
# ============================================================

def rectangle_area(
    length: float,
    width: float,
) -> float:

    if length < 0 or width < 0:
        raise ValueError(
            "Dimensions must be non-negative."
        )

    return (
        length * width
    )


def rectangle_perimeter(
    length: float,
    width: float,
) -> float:

    if length < 0 or width < 0:
        raise ValueError(
            "Dimensions must be non-negative."
        )

    return (
        2 * (
            length + width
        )
    )


def square_area(
    side: float,
) -> float:

    if side < 0:
        raise ValueError(
            "Side must be non-negative."
        )

    return side ** 2


def square_perimeter(
    side: float,
) -> float:

    if side < 0:
        raise ValueError(
            "Side must be non-negative."
        )

    return 4 * side


# ============================================================
# 3D SOLIDS
# ============================================================

def cube_volume(
    side: float,
) -> float:

    if side < 0:
        raise ValueError(
            "Side must be non-negative."
        )

    return side ** 3


def cube_surface_area(
    side: float,
) -> float:

    if side < 0:
        raise ValueError(
            "Side must be non-negative."
        )

    return 6 * side ** 2


def rectangular_prism_volume(
    length: float,
    width: float,
    height: float,
) -> float:

    if (
        length < 0
        or width < 0
        or height < 0
    ):

        raise ValueError(
            "Dimensions must be non-negative."
        )

    return (
        length
        * width
        * height
    )


def rectangular_prism_surface_area(
    length: float,
    width: float,
    height: float,
) -> float:

    if (
        length < 0
        or width < 0
        or height < 0
    ):

        raise ValueError(
            "Dimensions must be non-negative."
        )

    return 2 * (
        length * width
        + length * height
        + width * height
    )


def sphere_volume(
    radius: float,
) -> float:

    if radius < 0:
        raise ValueError(
            "Radius must be non-negative."
        )

    return (
        4
        / 3
        * math.pi
        * radius ** 3
    )


def sphere_surface_area(
    radius: float,
) -> float:

    if radius < 0:
        raise ValueError(
            "Radius must be non-negative."
        )

    return (
        4
        * math.pi
        * radius ** 2
    )


def cylinder_volume(
    radius: float,
    height: float,
) -> float:

    if radius < 0 or height < 0:
        raise ValueError(
            "Dimensions must be non-negative."
        )

    return (
        math.pi
        * radius ** 2
        * height
    )


def cylinder_surface_area(
    radius: float,
    height: float,
) -> float:

    if radius < 0 or height < 0:
        raise ValueError(
            "Dimensions must be non-negative."
        )

    return (
        2
        * math.pi
        * radius
        * (
            radius + height
        )
    )


def cone_volume(
    radius: float,
    height: float,
) -> float:

    if radius < 0 or height < 0:
        raise ValueError(
            "Dimensions must be non-negative."
        )

    return (
        math.pi
        * radius ** 2
        * height
        / 3
    )


# ============================================================
# POLAR / CARTESIAN CONVERSION
# ============================================================

def polar_to_cartesian(
    radius: float,
    angle_radians: float,
) -> tuple[float, float]:

    return (
        radius
        * math.cos(
            angle_radians
        ),
        radius
        * math.sin(
            angle_radians
        ),
    )


def cartesian_to_polar(
    x: float,
    y: float,
) -> tuple[float, float]:

    return (
        math.hypot(x, y),
        math.atan2(y, x),
    )


# ============================================================
# DISTANCE
# ============================================================

def distance_2d(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
) -> float:

    return math.hypot(
        x2 - x1,
        y2 - y1,
    )


def distance_3d(
    x1: float,
    y1: float,
    z1: float,
    x2: float,
    y2: float,
    z2: float,
) -> float:

    return math.sqrt(
        (x2 - x1) ** 2
        + (y2 - y1) ** 2
        + (z2 - z1) ** 2
    )


# ============================================================
# VECTOR ANGLE
# ============================================================

def angle_between_vectors_2d(
    ax: float,
    ay: float,
    bx: float,
    by: float,
) -> float:

    magnitude_a = math.hypot(
        ax,
        ay,
    )

    magnitude_b = math.hypot(
        bx,
        by,
    )

    if (
        magnitude_a == 0
        or magnitude_b == 0
    ):

        raise ValueError(
            "Zero-length vectors have no defined angle."
        )

    dot = (
        ax * bx
        + ay * by
    )

    value = (
        dot
        / (
            magnitude_a
            * magnitude_b
        )
    )

    value = max(
        -1.0,
        min(1.0, value),
    )

    return math.acos(value)
