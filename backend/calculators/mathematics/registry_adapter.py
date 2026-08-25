
"""
Generic function adapter for Mathematics calculators.

This adapter intentionally lives in the Mathematics module
until the common function-calculator abstraction is promoted
to backend.core as part of the broader architecture cleanup.
"""

import inspect
from typing import Any, Callable

from backend.core.calculator import Calculator


class FunctionCalculator(Calculator):

    def __init__(
        self,
        calculator_id: str,
        name: str,
        category: str,
        description: str,
        function: Callable[..., Any],
    ):

        self.id = calculator_id
        self.name = name
        self.category = category
        self.description = description
        self.function = function

    def calculate(
        self,
        **inputs,
    ) -> dict[str, Any]:

        signature = inspect.signature(
            self.function
        )

        parameters = list(
            signature.parameters.values()
        )

        positional = []

        keyword = {}

        for parameter in parameters:

            if (
                parameter.kind
                == inspect.Parameter.VAR_POSITIONAL
            ):

                value = inputs.get(
                    parameter.name
                )

                if value is None:
                    continue

                if not isinstance(
                    value,
                    (list, tuple),
                ):

                    raise ValueError(
                        f"Variadic input "
                        f"'{parameter.name}' "
                        f"must be a list."
                    )

                positional.extend(
                    value
                )

                continue

            if (
                parameter.name
                in inputs
            ):

                keyword[
                    parameter.name
                ] = inputs[
                    parameter.name
                ]

        result = self.function(
            *positional,
            **keyword,
        )

        return {
            "result": result,
        }
