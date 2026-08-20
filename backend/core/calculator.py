
from abc import ABC, abstractmethod
from typing import Any


class Calculator(ABC):
    """
    Base interface for all engineering calculators.
    """

    id: str
    name: str
    category: str
    description: str

    @abstractmethod
    def calculate(self, **inputs) -> dict[str, Any]:
        """
        Perform the engineering calculation.
        """
        raise NotImplementedError
