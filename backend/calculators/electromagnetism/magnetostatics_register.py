"""
Magnetostatics calculator registration.
"""

from backend.calculators.electromagnetism.magnetostatics_calculators import (
    build_magnetostatics_calculators,
)


def register_magnetostatics_calculators(registry):
    """
    Register all Phase 2 magnetostatics calculators.
    """
    calculators = build_magnetostatics_calculators()

    for calculator in calculators:
        registry.register(calculator)

    return len(calculators)
