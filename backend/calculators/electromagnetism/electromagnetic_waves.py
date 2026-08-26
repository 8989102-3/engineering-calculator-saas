
"""
Electromagnetic waves and Maxwell-equation foundation.

Phase 6 of the Engineering Calculator SaaS electromagnetism module.

This module uses the shared mathematics engine wherever applicable.
"""

import math

from backend.math_engine import (
    add,
    subtract,
    multiply,
    divide,
    power,
    square,
    square_root,
    sine,
    cosine,
    dot_product,
    cross_product,
    vector_magnitude,
    scalar_vector,
)

EPSILON_0 = 8.8541878128e-12
MU_0 = 4.0 * math.pi * 1e-7


# ============================================================================
# ELECTROMAGNETIC WAVE SPEED
# ============================================================================

def electromagnetic_wave_speed(
    permeability=MU_0,
    permittivity=EPSILON_0,
):
    """
    Electromagnetic wave propagation speed.

        c = 1 / sqrt(mu * epsilon)
    """
    if permeability <= 0:
        raise ValueError("permeability must be positive")

    if permittivity <= 0:
        raise ValueError("permittivity must be positive")

    return 1.0 / math.sqrt(
        permeability * permittivity
    )


# ============================================================================
# WAVELENGTH / FREQUENCY
# ============================================================================

def wavelength_from_frequency(
    frequency,
    wave_speed=None,
):
    """
    Wavelength from frequency.

        lambda = v / f
    """
    if frequency == 0:
        raise ValueError("frequency must be non-zero")

    if wave_speed is None:
        wave_speed = electromagnetic_wave_speed()

    return wave_speed / frequency


def frequency_from_wavelength(
    wavelength,
    wave_speed=None,
):
    """
    Frequency from wavelength.

        f = v / lambda
    """
    if wavelength == 0:
        raise ValueError("wavelength must be non-zero")

    if wave_speed is None:
        wave_speed = electromagnetic_wave_speed()

    return wave_speed / wavelength


# ============================================================================
# ANGULAR FREQUENCY / WAVE NUMBER
# ============================================================================

def wave_angular_frequency(frequency):
    """
    Angular frequency.

        omega = 2*pi*f
    """
    return 2.0 * math.pi * frequency


def wave_number(wavelength):
    """
    Wave number.

        k = 2*pi/lambda
    """
    if wavelength == 0:
        raise ValueError("wavelength must be non-zero")

    return 2.0 * math.pi / wavelength


# ============================================================================
# ELECTRIC / MAGNETIC FIELD AMPLITUDE RELATIONS
# ============================================================================

def magnetic_field_amplitude_from_electric(
    electric_field_amplitude,
    wave_speed=None,
):
    """
    Plane-wave relation.

        B0 = E0 / v
    """
    if wave_speed is None:
        wave_speed = electromagnetic_wave_speed()

    if wave_speed == 0:
        raise ValueError("wave speed must be non-zero")

    return electric_field_amplitude / wave_speed


def electric_field_amplitude_from_magnetic(
    magnetic_field_amplitude,
    wave_speed=None,
):
    """
    Plane-wave relation.

        E0 = v * B0
    """
    if wave_speed is None:
        wave_speed = electromagnetic_wave_speed()

    return wave_speed * magnetic_field_amplitude


# ============================================================================
# ELECTROMAGNETIC ENERGY DENSITY
# ============================================================================

def electric_energy_density(
    electric_field,
    permittivity=EPSILON_0,
):
    """
    Electric-field energy density.

        u_E = 1/2 * epsilon * E^2
    """
    return 0.5 * permittivity * electric_field ** 2


def magnetic_energy_density(
    magnetic_field,
    permeability=MU_0,
):
    """
    Magnetic-field energy density.

        u_B = B^2 / (2*mu)
    """
    if permeability == 0:
        raise ValueError("permeability must be non-zero")

    return magnetic_field ** 2 / (
        2.0 * permeability
    )


def electromagnetic_energy_density(
    electric_field,
    magnetic_field,
    permittivity=EPSILON_0,
    permeability=MU_0,
):
    """
    Total electromagnetic energy density.

        u = u_E + u_B
    """
    return (
        electric_energy_density(
            electric_field,
            permittivity,
        )
        + magnetic_energy_density(
            magnetic_field,
            permeability,
        )
    )


# ============================================================================
# POYNTING VECTOR
# ============================================================================

def poynting_vector(
    electric_field_vector,
    magnetic_field_vector,
):
    """
    Instantaneous Poynting vector.

        S = (1/mu) * (E x B)

    The returned vector is the electromagnetic energy-flux
    direction and magnitude in the supplied field representation.
    """
    return cross_product(
        electric_field_vector,
        magnetic_field_vector,
    )


def poynting_vector_magnitude(
    electric_field_vector,
    magnetic_field_vector,
    permeability=MU_0,
):
    """
    Magnitude of the Poynting vector.

        |S| = |E x B| / mu
    """
    if permeability == 0:
        raise ValueError("permeability must be non-zero")

    cross = cross_product(
        electric_field_vector,
        magnetic_field_vector,
    )

    return vector_magnitude(cross) / permeability


# ============================================================================
# PLANE-WAVE INTENSITY
# ============================================================================

def plane_wave_intensity_from_electric(
    electric_field_rms,
    wave_speed=None,
    permeability=MU_0,
):
    """
    Average intensity of a plane electromagnetic wave.

        I = E_rms^2 / (mu * v)
    """
    if wave_speed is None:
        wave_speed = electromagnetic_wave_speed(
            permeability=permeability
        )

    if permeability == 0 or wave_speed == 0:
        raise ValueError(
            "permeability and wave speed must be non-zero"
        )

    return (
        electric_field_rms ** 2
        / (permeability * wave_speed)
    )


def plane_wave_intensity_from_magnetic(
    magnetic_field_rms,
    wave_speed=None,
    permeability=MU_0,
):
    """
    Average intensity from magnetic-field RMS amplitude.

        I = v * B_rms^2 / mu
    """
    if wave_speed is None:
        wave_speed = electromagnetic_wave_speed(
            permeability=permeability
        )

    if permeability == 0:
        raise ValueError("permeability must be non-zero")

    return (
        wave_speed
        * magnetic_field_rms ** 2
        / permeability
    )


# ============================================================================
# MAXWELL EQUATION LOCAL RELATIONS
# ============================================================================

def gauss_electric_charge_density(
    electric_field_divergence,
    permittivity=EPSILON_0,
):
    """
    Local Gauss-law relation.

        rho = epsilon * div(E)
    """
    return permittivity * electric_field_divergence


def gauss_magnetic_charge_density(
    magnetic_field_divergence,
):
    """
    Gauss law for magnetism.

    In classical electromagnetism:

        div(B) = 0

    This function returns the magnetic charge-density-equivalent
    value implied by the classical Maxwell equation.
    """
    return magnetic_field_divergence


def faraday_field_curl(
    magnetic_field_rate,
):
    """
    Faraday-law local relation.

        curl(E) = -dB/dt
    """
    return -magnetic_field_rate


def ampere_maxwell_field_curl(
    current_density,
    electric_field_rate,
    permeability=MU_0,
    permittivity=EPSILON_0,
):
    """
    Ampere-Maxwell local relation.

        curl(B)
        = mu * J + mu * epsilon * dE/dt
    """
    return (
        permeability * current_density
        + permeability
        * permittivity
        * electric_field_rate
    )


# ============================================================================
# ELECTROMAGNETIC WAVE EQUATION COEFFICIENT
# ============================================================================

def wave_equation_coefficient(
    permeability=MU_0,
    permittivity=EPSILON_0,
):
    """
    Coefficient appearing in the electromagnetic wave equation.

        1 / v^2 = mu * epsilon
    """
    return permeability * permittivity


# ============================================================================
# PHOTON / WAVE ENERGY RELATION
# ============================================================================

def photon_energy_from_frequency(
    frequency,
    planck_constant=6.62607015e-34,
):
    """
    Photon energy.

        E = h*f
    """
    return planck_constant * frequency


def photon_frequency_from_energy(
    energy,
    planck_constant=6.62607015e-34,
):
    """
    Photon frequency.

        f = E/h
    """
    if planck_constant == 0:
        raise ValueError(
            "Planck constant must be non-zero"
        )

    return energy / planck_constant
