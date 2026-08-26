"""
Basic mathematical geometry.
"""

import math


def circle_area(
    radius: float,
) -> float:

    if radius < 0:
        raise ValueError(
            "Radius cannot be negative."
        )

    return math.pi * radius ** 2


def circle_circumference(
    radius: float,
) -> float:

    if radius < 0:
        raise ValueError(
            "Radius cannot be negative."
        )

    return 2 * math.pi * radius


def rectangle_area(
    length: float,
    width: float,
) -> float:

    return length * width


def triangle_area(
    base: float,
    height: float,
) -> float:

    return 0.5 * base * height


def sphere_volume(
    radius: float,
) -> float:

    if radius < 0:
        raise ValueError(
            "Radius cannot be negative."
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
            "Radius cannot be negative."
        )

    return (
        4
        * math.pi
        * radius ** 2
    )

def hypotenuse(a, b):
    import math
    return math.hypot(
        float(a),
        float(b)
    )

def triangle_heron(a, b, c):
    import math

    a = float(a)
    b = float(b)
    c = float(c)

    s = (a + b + c) / 2.0

    if (
        a <= 0
        or b <= 0
        or c <= 0
        or a + b <= c
        or a + c <= b
        or b + c <= a
    ):
        raise ValueError(
            "Invalid triangle side lengths."
        )

    return math.sqrt(
        s
        * (s - a)
        * (s - b)
        * (s - c)
    )

def cylinder_volume(radius, height):
    import math

    radius = float(radius)
    height = float(height)

    if radius < 0:
        raise ValueError(
            "Radius cannot be negative."
        )

    return (
        math.pi
        * radius ** 2
        * height
    )

def distance_2d(p1, p2):
    import math

    return math.sqrt(
        sum(
            (
                float(a) - float(b)
            ) ** 2
            for a, b in zip(p1, p2)
        )
    )

def distance_3d(p1, p2):
    import math

    return math.sqrt(
        sum(
            (
                float(a) - float(b)
            ) ** 2
            for a, b in zip(p1, p2)
        )
    )

def vector_angle(v1, v2):
    import math

    dot = sum(
        float(a) * float(b)
        for a, b in zip(v1, v2)
    )

    m1 = math.sqrt(
        sum(float(x) ** 2 for x in v1)
    )

    m2 = math.sqrt(
        sum(float(x) ** 2 for x in v2)
    )

    if m1 == 0 or m2 == 0:
        raise ValueError(
            "Cannot determine angle involving zero vector."
        )

    value = dot / (m1 * m2)

    value = max(
        -1.0,
        min(1.0, value)
    )

    return math.acos(value)

def polar_to_cartesian(radius, angle):
    import math

    radius = float(radius)
    angle = float(angle)

    return (
        radius * math.cos(angle),
        radius * math.sin(angle),
    )
