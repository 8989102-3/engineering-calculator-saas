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
