"""
Electromagnetism calculator adapters.

These adapters expose the scientific electromagnetism foundation
through the project's central Calculator ABC.
"""

from backend.core.calculator import Calculator

from backend.calculators.electromagnetism.electrostatics import (
    coulomb_force,
    coulomb_force_signed,
    electric_field_point_charge,
    electric_field_point_charge_signed,
    electric_potential_point_charge,
    electric_force_from_field,
    electric_potential_energy,
    electric_field_superposition,
    electric_potential_superposition,
    electric_field_vector_superposition,
    electric_field_magnitude,
    electric_dipole_moment,
    dipole_electric_potential,
    dipole_electric_field_axial,
    dipole_electric_field_equatorial,
    electric_flux,
    gauss_enclosed_charge,
    gauss_electric_field_point_charge,
)


class ElectromagnetismCalculator(Calculator):
    """
    Concrete Calculator adapter for electromagnetism functions.
    """

    def __init__(
        self,
        calculator_id,
        function,
        inputs=None,
    ):
        self.id = calculator_id
        self.function = function
        self.inputs = inputs or {}

    def calculate(self, **kwargs):
        """
        Execute the underlying electromagnetism function.
        """

        result = self.function(
            **kwargs
        )

        return {
            "calculator_id": self.id,
            "result": result,
        }


CALCULATORS = {

    "electromagnetism-coulomb-force": {
        "function": coulomb_force,
        "inputs": {
            "q1": "float",
            "q2": "float",
            "distance": "float",
        },
    },

    "electromagnetism-coulomb-force-signed": {
        "function": coulomb_force_signed,
        "inputs": {
            "q1": "float",
            "q2": "float",
            "distance": "float",
        },
    },

    "electromagnetism-electric-field-point-charge": {
        "function": electric_field_point_charge,
        "inputs": {
            "charge": "float",
            "distance": "float",
        },
    },

    "electromagnetism-electric-field-point-charge-signed": {
        "function": electric_field_point_charge_signed,
        "inputs": {
            "charge": "float",
            "distance": "float",
        },
    },

    "electromagnetism-electric-potential-point-charge": {
        "function": electric_potential_point_charge,
        "inputs": {
            "charge": "float",
            "distance": "float",
        },
    },

    "electromagnetism-electric-force-from-field": {
        "function": electric_force_from_field,
        "inputs": {
            "charge": "float",
            "electric_field": "float",
        },
    },

    "electromagnetism-electric-potential-energy": {
        "function": electric_potential_energy,
        "inputs": {
            "charge": "float",
            "potential": "float",
        },
    },

    "electromagnetism-electric-field-superposition": {
        "function": electric_field_superposition,
        "inputs": {
            "fields": "list",
        },
    },

    "electromagnetism-electric-potential-superposition": {
        "function": electric_potential_superposition,
        "inputs": {
            "potentials": "list",
        },
    },

    "electromagnetism-electric-field-vector-superposition": {
        "function": electric_field_vector_superposition,
        "inputs": {
            "fields": "list",
        },
    },

    "electromagnetism-electric-field-magnitude": {
        "function": electric_field_magnitude,
        "inputs": {
            "field_vector": "list",
        },
    },

    "electromagnetism-electric-dipole-moment": {
        "function": electric_dipole_moment,
        "inputs": {
            "charge": "float",
            "separation": "float",
        },
    },

    "electromagnetism-dipole-electric-potential": {
        "function": dipole_electric_potential,
        "inputs": {
            "dipole_moment": "float",
            "distance": "float",
            "angle": "float",
        },
    },

    "electromagnetism-dipole-electric-field-axial": {
        "function": dipole_electric_field_axial,
        "inputs": {
            "dipole_moment": "float",
            "distance": "float",
        },
    },

    "electromagnetism-dipole-electric-field-equatorial": {
        "function": dipole_electric_field_equatorial,
        "inputs": {
            "dipole_moment": "float",
            "distance": "float",
        },
    },

    "electromagnetism-electric-flux": {
        "function": electric_flux,
        "inputs": {
            "electric_field": "float",
            "area": "float",
            "angle": "float",
        },
    },

    "electromagnetism-gauss-enclosed-charge": {
        "function": gauss_enclosed_charge,
        "inputs": {
            "electric_flux": "float",
        },
    },

    "electromagnetism-gauss-electric-field-point-charge": {
        "function": gauss_electric_field_point_charge,
        "inputs": {
            "charge": "float",
            "distance": "float",
        },
    },
}
