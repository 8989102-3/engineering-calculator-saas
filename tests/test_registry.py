
from backend.calculator_registry import registry


def test_reynolds_registered():

    calculator = registry.get(
        "reynolds-number"
    )

    assert calculator.name == "Reynolds Number"

    assert calculator.category == "Fluid Mechanics"


def test_registry_metadata():

    calculators = registry.metadata()

    assert len(calculators) >= 1

    ids = [
        calculator["id"]
        for calculator in calculators
    ]

    assert "reynolds-number" in ids
