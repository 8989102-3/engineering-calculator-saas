"""
Classical Mechanics Registry Adapter

Adapts the validated Classical Mechanics calculation
functions to the Engineering Calculator SaaS Calculator
interface.

The underlying physics modules are intentionally left
unchanged.
"""

from __future__ import annotations

import inspect
import re
from typing import Any, Callable

from backend.core.calculator import Calculator

from backend.calculators.classical_mechanics import (
    kinematics,
    newtonian,
    energy,
    momentum,
    circular_motion,
    rotation,
    statics,
    gravity,
    oscillations,
    rigid_body,
    collisions,
    advanced_rigid_body,
)


def _humanize(name: str) -> str:
    """
    Convert a Python function name into a readable
    calculator name.
    """

    name = name.replace("_", " ")

    replacements = {
        "shm": "SHM",
        "cm": "Center of Mass",
        "ke": "Kinetic Energy",
        "ω": "Angular Velocity",
    }

    words = name.split()

    result = []

    for word in words:
        if word.lower() == "shm":
            result.append("SHM")
        else:
            result.append(word.capitalize())

    return " ".join(result)


def _calculator_id(
    category: str,
    function_name: str,
) -> str:
    """
    Generate stable calculator IDs.
    """

    text = (
        f"{category}-{function_name}"
        .lower()
        .replace("_", "-")
    )

    text = re.sub(
        r"[^a-z0-9-]+",
        "-",
        text,
    )

    text = re.sub(
        r"-+",
        "-",
        text,
    ).strip("-")

    return text


class FunctionCalculator(Calculator):
    """
    Generic adapter around a validated engineering
    calculation function.
    """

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

    def calculate(self, **inputs) -> dict[str, Any]:
        """
        Execute the underlying physics function.

        Normal parameters are passed as keyword arguments.

        Variadic positional parameters such as:

            def f(*values):

        are supplied through the corresponding input
        collection and expanded positionally.
        """

        signature = inspect.signature(
            self.function
        )

        positional_args = []
        keyword_args = {}

        for parameter in signature.parameters.values():

            if parameter.kind is (
                inspect.Parameter.VAR_POSITIONAL
            ):

                values = inputs.get(
                    parameter.name
                )

                if values is None:
                    values = []

                if not isinstance(
                    values,
                    (list, tuple),
                ):
                    raise ValueError(
                        f"Input '{parameter.name}' "
                        f"must be a list or tuple."
                    )

                positional_args.extend(
                    values
                )

                continue

            if parameter.name in inputs:

                keyword_args[
                    parameter.name
                ] = inputs[
                    parameter.name
                ]

        result = self.function(
            *positional_args,
            **keyword_args,
        )

        return {
            "result": result,
        }


_CLASSICAL_MODULES = [
    (
        "Kinematics",
        kinematics,
    ),
    (
        "Newtonian Mechanics",
        newtonian,
    ),
    (
        "Work, Energy & Power",
        energy,
    ),
    (
        "Momentum & Impulse",
        momentum,
    ),
    (
        "Circular Motion",
        circular_motion,
    ),
    (
        "Rotational Mechanics",
        rotation,
    ),
    (
        "Statics & Equilibrium",
        statics,
    ),
    (
        "Gravity & Orbital Mechanics",
        gravity,
    ),
    (
        "Oscillations & SHM",
        oscillations,
    ),
    (
        "Rigid-Body & Rolling",
        rigid_body,
    ),
    (
        "Collisions & Center of Mass",
        collisions,
    ),
    (
        "Advanced Rigid-Body Dynamics",
        advanced_rigid_body,
    ),
]


def build_classical_mechanics_calculators():
    """
    Discover all public calculation functions in the
    validated Classical Mechanics modules and adapt
    them to the Calculator interface.
    """

    calculators = []

    for category, module in _CLASSICAL_MODULES:

        for function_name, function in inspect.getmembers(
            module,
            inspect.isfunction,
        ):

            # Only functions defined in the target module.
            if function.__module__ != module.__name__:
                continue

            # Ignore private helpers.
            if function_name.startswith("_"):
                continue

            calculator_id = _calculator_id(
                category,
                function_name,
            )

            name = _humanize(
                function_name
            )

            description = (
                f"Classical Mechanics — "
                f"{category}: {name}."
            )

            calculators.append(
                FunctionCalculator(
                    calculator_id=calculator_id,
                    name=name,
                    category=category,
                    description=description,
                    function=function,
                )
            )

    return calculators


CLASSICAL_MECHANICS_CALCULATORS = (
    build_classical_mechanics_calculators()
)
