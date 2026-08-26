
"""
Phase 4 electromagnetism calculator registration.
"""

from backend.core.calculator import Calculator

from .induction_calculators import CALCULATORS


class InductionCalculator(Calculator):
    """
    Concrete Calculator adapter for a Phase 4 function.
    """

    def __init__(self, calculator_id, specification):
        self.id = calculator_id
        self.name = calculator_id
        self.inputs = specification.get("inputs", [])
        self.function = specification["function"]

    def calculate(self, **kwargs):
        return self.function(**kwargs)


def register_induction_calculators(registry):
    """
    Register all Phase 4 induction calculators.

    Returns the number registered.
    """
    count = 0

    for calculator_id, specification in CALCULATORS.items():
        calculator = InductionCalculator(
            calculator_id,
            specification,
        )
        registry.register(calculator)
        count += 1

    return count
