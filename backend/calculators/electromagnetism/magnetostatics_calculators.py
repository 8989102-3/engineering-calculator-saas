"""
Magnetostatics calculator adapters.

Concrete implementations of the project's abstract Calculator ABC.
"""

from backend.core.calculator import Calculator

from backend.calculators.electromagnetism.magnetostatics import (
    magnetic_field_long_wire,
    magnetic_field_biot_savart,
    magnetic_force_moving_charge,
    magnetic_force_current_wire,
    magnetic_flux,
    magnetic_dipole_moment,
    magnetic_dipole_torque,
    magnetic_dipole_potential_energy,
    solenoid_magnetic_field,
    toroid_magnetic_field,
    magnetic_force_vector,
)


class MagnetostaticsCalculator(Calculator):
    """
    Concrete adapter around a magnetostatics function.
    """

    def __init__(
        self,
        calculator_id,
        function,
        inputs=None,
    ):
        self.id = calculator_id
        self.function = function
        self.inputs = inputs or []

    def calculate(self, **kwargs):
        result = self.function(**kwargs)

        return {
            "calculator_id": self.id,
            "result": result,
        }


CALCULATORS = {
    "electromagnetism-magnetic-field-long-wire": {
        "function": magnetic_field_long_wire,
        "inputs": ["current", "distance"],
    },
    "electromagnetism-magnetic-field-biot-savart": {
        "function": magnetic_field_biot_savart,
        "inputs": [
            "current",
            "length",
            "distance",
            "angle",
        ],
    },
    "electromagnetism-magnetic-force-moving-charge": {
        "function": magnetic_force_moving_charge,
        "inputs": [
            "charge",
            "velocity",
            "magnetic_field",
            "angle",
        ],
    },
    "electromagnetism-magnetic-force-current-wire": {
        "function": magnetic_force_current_wire,
        "inputs": [
            "current",
            "length",
            "magnetic_field",
            "angle",
        ],
    },
    "electromagnetism-magnetic-flux": {
        "function": magnetic_flux,
        "inputs": [
            "magnetic_field",
            "area",
            "angle",
        ],
    },
    "electromagnetism-magnetic-dipole-moment": {
        "function": magnetic_dipole_moment,
        "inputs": ["current", "area"],
    },
    "electromagnetism-magnetic-dipole-torque": {
        "function": magnetic_dipole_torque,
        "inputs": [
            "magnetic_moment",
            "magnetic_field",
            "angle",
        ],
    },
    "electromagnetism-magnetic-dipole-potential-energy": {
        "function": magnetic_dipole_potential_energy,
        "inputs": [
            "magnetic_moment",
            "magnetic_field",
            "angle",
        ],
    },
    "electromagnetism-solenoid-field": {
        "function": solenoid_magnetic_field,
        "inputs": [
            "turns_per_length",
            "current",
        ],
    },
    "electromagnetism-toroid-field": {
        "function": toroid_magnetic_field,
        "inputs": [
            "turns",
            "current",
            "radius",
        ],
    },
    "electromagnetism-magnetic-force-vector": {
        "function": magnetic_force_vector,
        "inputs": [
            "charge",
            "velocity_vector",
            "magnetic_field_vector",
        ],
    },
}


def build_magnetostatics_calculators():
    """
    Build all Phase 2 concrete calculator adapters.
    """
    return [
        MagnetostaticsCalculator(
            calculator_id=calculator_id,
            function=specification["function"],
            inputs=specification["inputs"],
        )
        for calculator_id, specification
        in CALCULATORS.items()
    ]
