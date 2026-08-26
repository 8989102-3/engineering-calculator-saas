
"""
Phase 4 electromagnetic induction calculator adapters.
"""

from .induction import (
    faraday_induced_emf,
    faraday_induced_emf_n_turns,
    induced_emf_from_flux_change,
    motional_emf,
    motional_emf_angle,
    motional_emf_vector,
    flux_linkage,
    self_inductance,
    inductive_emf,
    inductive_voltage,
    magnetic_energy_inductor,
    solenoid_inductance,
    air_core_solenoid_inductance,
    toroid_inductance,
    air_core_toroid_inductance,
    rl_time_constant,
    rl_current_growth,
    rl_current_decay,
    rl_voltage_growth,
    rl_inductor_voltage_growth,
    magnetic_flux_from_inductance,
    current_from_magnetic_energy,
)


CALCULATORS = {
    "electromagnetism-faraday-induced-emf": {
        "function": faraday_induced_emf,
        "inputs": ["flux_rate"],
    },
    "electromagnetism-faraday-induced-emf-n-turns": {
        "function": faraday_induced_emf_n_turns,
        "inputs": ["turns", "flux_rate"],
    },
    "electromagnetism-induced-emf-flux-change": {
        "function": induced_emf_from_flux_change,
        "inputs": [
            "flux_initial",
            "flux_final",
            "time_initial",
            "time_final",
        ],
    },
    "electromagnetism-motional-emf": {
        "function": motional_emf,
        "inputs": [
            "magnetic_field",
            "length",
            "velocity",
        ],
    },
    "electromagnetism-motional-emf-angle": {
        "function": motional_emf_angle,
        "inputs": [
            "magnetic_field",
            "length",
            "velocity",
            "angle",
        ],
    },
    "electromagnetism-motional-emf-vector": {
        "function": motional_emf_vector,
        "inputs": [
            "velocity_vector",
            "magnetic_field_vector",
            "length_vector",
        ],
    },
    "electromagnetism-flux-linkage": {
        "function": flux_linkage,
        "inputs": ["turns", "magnetic_flux"],
    },
    "electromagnetism-self-inductance": {
        "function": self_inductance,
        "inputs": ["flux_linkage_value", "current"],
    },
    "electromagnetism-inductive-emf": {
        "function": inductive_emf,
        "inputs": ["inductance", "current_rate"],
    },
    "electromagnetism-inductive-voltage": {
        "function": inductive_voltage,
        "inputs": ["inductance", "current_rate"],
    },
    "electromagnetism-magnetic-energy-inductor": {
        "function": magnetic_energy_inductor,
        "inputs": ["inductance", "current"],
    },
    "electromagnetism-solenoid-inductance": {
        "function": solenoid_inductance,
        "inputs": [
            "permeability",
            "turns",
            "area",
            "length",
        ],
    },
    "electromagnetism-air-core-solenoid-inductance": {
        "function": air_core_solenoid_inductance,
        "inputs": ["turns", "area", "length"],
    },
    "electromagnetism-toroid-inductance": {
        "function": toroid_inductance,
        "inputs": [
            "permeability",
            "turns",
            "area",
            "mean_radius",
        ],
    },
    "electromagnetism-air-core-toroid-inductance": {
        "function": air_core_toroid_inductance,
        "inputs": ["turns", "area", "mean_radius"],
    },
    "electromagnetism-rl-time-constant": {
        "function": rl_time_constant,
        "inputs": ["inductance", "resistance"],
    },
    "electromagnetism-rl-current-growth": {
        "function": rl_current_growth,
        "inputs": [
            "voltage",
            "resistance",
            "inductance",
            "time",
        ],
    },
    "electromagnetism-rl-current-decay": {
        "function": rl_current_decay,
        "inputs": [
            "initial_current",
            "resistance",
            "inductance",
            "time",
        ],
    },
    "electromagnetism-rl-voltage-growth": {
        "function": rl_voltage_growth,
        "inputs": [
            "voltage",
            "resistance",
            "inductance",
            "time",
        ],
    },
    "electromagnetism-rl-inductor-voltage-growth": {
        "function": rl_inductor_voltage_growth,
        "inputs": [
            "voltage",
            "resistance",
            "inductance",
            "time",
        ],
    },
    "electromagnetism-magnetic-flux-from-inductance": {
        "function": magnetic_flux_from_inductance,
        "inputs": ["inductance", "current"],
    },
    "electromagnetism-current-from-magnetic-energy": {
        "function": current_from_magnetic_energy,
        "inputs": ["inductance", "energy"],
    },
}
