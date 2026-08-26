"""
Electromagnetism calculator registration.
"""

from backend.calculators.electromagnetism.electrostatics_calculators import (
    CALCULATORS,
    ElectromagnetismCalculator,
)


def register_electromagnetism_calculators(registry):
    """
    Register all electromagnetism calculators.

    The central CalculatorRegistry expects concrete Calculator
    instances rather than raw functions.
    """

    count = 0

    for calculator_id, specification in CALCULATORS.items():

        calculator = ElectromagnetismCalculator(
            calculator_id=calculator_id,
            function=specification["function"],
            inputs=specification.get(
                "inputs",
                {},
            ),
        )

        registry.register(
            calculator
        )

        count += 1

    return count
