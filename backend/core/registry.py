
from backend.core.calculator import Calculator


class CalculatorRegistry:
    """
    Central registry for all engineering calculators.
    """

    def __init__(self):
        self._calculators: dict[str, Calculator] = {}

    def register(self, calculator: Calculator):
        if calculator.id in self._calculators:
            raise ValueError(
                f"Calculator '{calculator.id}' already exists."
            )

        self._calculators[calculator.id] = calculator

    def get(self, calculator_id: str) -> Calculator:
        if calculator_id not in self._calculators:
            raise KeyError(
                f"Calculator '{calculator_id}' not found."
            )

        return self._calculators[calculator_id]

    def all(self) -> list[Calculator]:
        return list(self._calculators.values())

    def metadata(self) -> list[dict]:
        return [
            {
                "id": calculator.id,
                "name": calculator.name,
                "category": calculator.category,
                "description": calculator.description,
            }
            for calculator in self._calculators.values()
        ]
