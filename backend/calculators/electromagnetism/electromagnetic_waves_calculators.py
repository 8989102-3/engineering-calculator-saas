
"""
Electromagnetic waves and Maxwell-equation calculator adapters.

Phase 6 of the Engineering Calculator SaaS electromagnetism module.
"""

from backend.calculators.electromagnetism import electromagnetic_waves


CALCULATORS = {

    # -------------------------------------------------------------------------
    # Wave propagation
    # -------------------------------------------------------------------------

    "electromagnetism-wave-speed": {
        "function": electromagnetic_waves.electromagnetic_wave_speed,
        "inputs": [
            "permeability",
            "permittivity",
        ],
    },

    "electromagnetism-wavelength-from-frequency": {
        "function": electromagnetic_waves.wavelength_from_frequency,
        "inputs": [
            "frequency",
            "wave_speed",
        ],
    },

    "electromagnetism-frequency-from-wavelength": {
        "function": electromagnetic_waves.frequency_from_wavelength,
        "inputs": [
            "wavelength",
            "wave_speed",
        ],
    },

    "electromagnetism-wave-angular-frequency": {
        "function": electromagnetic_waves.wave_angular_frequency,
        "inputs": [
            "frequency",
        ],
    },

    "electromagnetism-wave-number": {
        "function": electromagnetic_waves.wave_number,
        "inputs": [
            "wavelength",
        ],
    },

    # -------------------------------------------------------------------------
    # Electric / magnetic field amplitudes
    # -------------------------------------------------------------------------

    "electromagnetism-magnetic-field-amplitude-from-electric": {
        "function": (
            electromagnetic_waves
            .magnetic_field_amplitude_from_electric
        ),
        "inputs": [
            "electric_field_amplitude",
            "wave_speed",
        ],
    },

    "electromagnetism-electric-field-amplitude-from-magnetic": {
        "function": (
            electromagnetic_waves
            .electric_field_amplitude_from_magnetic
        ),
        "inputs": [
            "magnetic_field_amplitude",
            "wave_speed",
        ],
    },

    # -------------------------------------------------------------------------
    # Electromagnetic energy density
    # -------------------------------------------------------------------------

    "electromagnetism-electric-energy-density": {
        "function": electromagnetic_waves.electric_energy_density,
        "inputs": [
            "electric_field",
            "permittivity",
        ],
    },

    "electromagnetism-magnetic-energy-density": {
        "function": electromagnetic_waves.magnetic_energy_density,
        "inputs": [
            "magnetic_field",
            "permeability",
        ],
    },

    "electromagnetism-total-energy-density": {
        "function": (
            electromagnetic_waves
            .electromagnetic_energy_density
        ),
        "inputs": [
            "electric_field",
            "magnetic_field",
            "permittivity",
            "permeability",
        ],
    },

    # -------------------------------------------------------------------------
    # Poynting vector
    # -------------------------------------------------------------------------

    "electromagnetism-poynting-vector": {
        "function": electromagnetic_waves.poynting_vector,
        "inputs": [
            "electric_field_vector",
            "magnetic_field_vector",
        ],
    },

    "electromagnetism-poynting-vector-magnitude": {
        "function": (
            electromagnetic_waves
            .poynting_vector_magnitude
        ),
        "inputs": [
            "electric_field_vector",
            "magnetic_field_vector",
            "permeability",
        ],
    },

    # -------------------------------------------------------------------------
    # Plane-wave intensity
    # -------------------------------------------------------------------------

    "electromagnetism-plane-wave-intensity-electric": {
        "function": (
            electromagnetic_waves
            .plane_wave_intensity_from_electric
        ),
        "inputs": [
            "electric_field_rms",
            "wave_speed",
            "permeability",
        ],
    },

    "electromagnetism-plane-wave-intensity-magnetic": {
        "function": (
            electromagnetic_waves
            .plane_wave_intensity_from_magnetic
        ),
        "inputs": [
            "magnetic_field_rms",
            "wave_speed",
            "permeability",
        ],
    },

    # -------------------------------------------------------------------------
    # Maxwell equations
    # -------------------------------------------------------------------------

    "electromagnetism-gauss-electric-charge-density": {
        "function": (
            electromagnetic_waves
            .gauss_electric_charge_density
        ),
        "inputs": [
            "electric_field_divergence",
            "permittivity",
        ],
    },

    "electromagnetism-gauss-magnetic-charge-density": {
        "function": (
            electromagnetic_waves
            .gauss_magnetic_charge_density
        ),
        "inputs": [
            "magnetic_field_divergence",
        ],
    },

    "electromagnetism-faraday-field-curl": {
        "function": (
            electromagnetic_waves
            .faraday_field_curl
        ),
        "inputs": [
            "magnetic_field_rate",
        ],
    },

    "electromagnetism-ampere-maxwell-field-curl": {
        "function": (
            electromagnetic_waves
            .ampere_maxwell_field_curl
        ),
        "inputs": [
            "current_density",
            "electric_field_rate",
            "permeability",
            "permittivity",
        ],
    },

    # -------------------------------------------------------------------------
    # Wave equation
    # -------------------------------------------------------------------------

    "electromagnetism-wave-equation-coefficient": {
        "function": (
            electromagnetic_waves
            .wave_equation_coefficient
        ),
        "inputs": [
            "permeability",
            "permittivity",
        ],
    },

    # -------------------------------------------------------------------------
    # Photon relations
    # -------------------------------------------------------------------------

    "electromagnetism-photon-energy-from-frequency": {
        "function": (
            electromagnetic_waves
            .photon_energy_from_frequency
        ),
        "inputs": [
            "frequency",
            "planck_constant",
        ],
    },

    "electromagnetism-photon-frequency-from-energy": {
        "function": (
            electromagnetic_waves
            .photon_frequency_from_energy
        ),
        "inputs": [
            "energy",
            "planck_constant",
        ],
    },
}
