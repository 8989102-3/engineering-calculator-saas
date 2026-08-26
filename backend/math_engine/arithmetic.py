"""
Core arithmetic operations.
"""


def add(
    a: float,
    b: float,
) -> float:

    return a + b


def subtract(
    a: float,
    b: float,
) -> float:

    return a - b


def multiply(
    a: float,
    b: float,
) -> float:

    return a * b


def divide(
    a: float,
    b: float,
) -> float:

    if b == 0:
        raise ValueError(
            "Division by zero is undefined."
        )

    return a / b


def sum_values(
    *values: float,
) -> float:

    return sum(values)


def product_values(
    *values: float,
) -> float:

    result = 1

    for value in values:
        result *= value

    return result

def absolute_value(value):
    return abs(value)
