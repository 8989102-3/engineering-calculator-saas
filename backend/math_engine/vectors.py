"""
Core vector operations.
"""

import math


def vector_add(
    a,
    b,
):

    if len(a) != len(b):
        raise ValueError(
            "Vectors must have equal dimensions."
        )

    return [
        x + y
        for x, y in zip(a, b)
    ]


def vector_subtract(
    a,
    b,
):

    if len(a) != len(b):
        raise ValueError(
            "Vectors must have equal dimensions."
        )

    return [
        x - y
        for x, y in zip(a, b)
    ]


def scalar_multiply(
    scalar,
    vector,
):

    return [
        scalar * value
        for value in vector
    ]


def dot_product(
    a,
    b,
):

    if len(a) != len(b):
        raise ValueError(
            "Vectors must have equal dimensions."
        )

    return sum(
        x * y
        for x, y in zip(a, b)
    )


def vector_magnitude(
    vector,
):

    return math.sqrt(
        sum(
            value ** 2
            for value in vector
        )
    )


def unit_vector(
    vector,
):

    magnitude = vector_magnitude(
        vector
    )

    if magnitude == 0:
        raise ValueError(
            "Zero vector has no unit vector."
        )

    return [
        value / magnitude
        for value in vector
    ]

def scalar_vector(scalar, vector):
    return [
        scalar * x
        for x in vector
    ]

def vector_scalar_multiply(vector, scalar):
    return [
        scalar * x
        for x in vector
    ]

def cross_product(a, b):
    if len(a) != 3 or len(b) != 3:
        raise ValueError(
            "Cross product requires 3D vectors."
        )

    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]

def vector_projection(vector, onto):
    denominator = dot_product(
        onto,
        onto
    )

    if denominator == 0:
        raise ValueError(
            "Cannot project onto zero vector."
        )

    scale = (
        dot_product(vector, onto)
        / denominator
    )

    return [
        scale * x
        for x in onto
    ]


# ============================================================================
# VECTOR ANGLE
# ============================================================================

def vector_angle(a, b):
    """
    Return the angle between two vectors in radians.

    The result is constrained to [0, pi].

    Parameters
    ----------
    a : sequence of numbers
        First vector.
    b : sequence of numbers
        Second vector.

    Returns
    -------
    float
        Angle between the vectors in radians.
    """

    import math

    if len(a) != len(b):
        raise ValueError(
            "Vectors must have the same dimension."
        )

    magnitude_a = math.sqrt(
        sum(
            float(x) * float(x)
            for x in a
        )
    )

    magnitude_b = math.sqrt(
        sum(
            float(x) * float(x)
            for x in b
        )
    )

    if magnitude_a == 0 or magnitude_b == 0:
        raise ValueError(
            "Angle is undefined for a zero vector."
        )

    dot = sum(
        float(x) * float(y)
        for x, y in zip(a, b)
    )

    cosine_value = (
        dot /
        (magnitude_a * magnitude_b)
    )

    # Protect against floating-point drift such as
    # 1.0000000000000002 or -1.0000000000000002.
    cosine_value = max(
        -1.0,
        min(1.0, cosine_value)
    )

    return math.acos(cosine_value)




# ============================================================================
# OUTER PRODUCT
# ============================================================================

def outer_product(a, b):
    """
    Return the outer product of two vectors.

    For vectors

        a = [a1, a2, ..., am]
        b = [b1, b2, ..., bn]

    the result is an m x n matrix where

        result[i][j] = a[i] * b[j]

    Parameters
    ----------
    a : sequence of numbers
        First vector.
    b : sequence of numbers
        Second vector.

    Returns
    -------
    list[list]
        Outer-product matrix.
    """

    return [
        [
            x * y
            for y in b
        ]
        for x in a
    ]

