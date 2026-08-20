
"""
Dimensional Equation Validator

Provides reusable validation for equations.

Example:

    validate_equation(
        left=PRESSURE,
        right=FORCE / AREA,
    )

will verify that both sides have
the same physical dimensions.
"""


from backend.core.dimensions import (
    Dimension,
)


def validate_equation(
    left: Dimension,
    right: Dimension,
):

    if left != right:

        raise ValueError(

            "Equation is dimensionally "
            "inconsistent: "

            f"left={left}, "
            f"right={right}."

        )


    return True


def validate_sum(
    *terms,
):

    if not terms:

        raise ValueError(
            "At least one term is required."
        )


    reference = terms[0]


    for term in terms[1:]:

        if term != reference:

            raise ValueError(

                "Cannot add quantities with "
                "different dimensions: "

                f"{reference} vs {term}."

            )


    return True
