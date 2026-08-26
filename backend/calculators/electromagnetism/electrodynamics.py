
"""
Electrodynamics foundation.

Phase 3 covers time-dependent electromagnetic quantities:
- displacement current
- Ampere-Maxwell law
- Faraday induction
- induced EMF
- magnetic flux change
- electric flux change
- electromagnetic wave relations
- Poynting vector
- electromagnetic energy density
- wave impedance
"""

from math import pi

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
    vector_add,
    vector_subtract,
    scalar_vector,
    dot_product,
    cross_product,
    vector_magnitude,
    unit_vector,
)


# ---------------------------------------------------------------------------
# Fundamental constants
# ---------------------------------------------------------------------------

EPSILON_0 = 8.8541878128e-12       # F/m
MU_0 = 4.0 * pi * 1e-7             # H/m
C = 299792458.0                    # m/s
Z_0 = MU_0 * C                      # vacuum impedance


# ---------------------------------------------------------------------------
# Displacement current
# ---------------------------------------------------------------------------

def displacement_current(capacitance, voltage_rate):
    """
    I_d = C * dV/dt
    """
    return capacitance * voltage_rate


def displacement_current_from_electric_flux(
    epsilon_0,
    electric_flux_rate,
):
    """
    I_d = epsilon_0 * d(Phi_E)/dt
    """
    return epsilon_0 * electric_flux_rate


# ---------------------------------------------------------------------------
# Ampere-Maxwell law
# ---------------------------------------------------------------------------

def ampere_maxwell_current(
    conduction_current,
    displacement_current_value,
):
    """
    Effective current enclosed by the Ampere-Maxwell law.

    I_total = I_conduction + I_displacement
    """
    return conduction_current + displacement_current_value


def magnetic_field_from_total_current(
    current,
    radius,
    permeability=MU_0,
):
    """
    Long-wire magnetic field using the effective enclosed current:

        B = mu * I / (2*pi*r)
    """
    return permeability * current / (2.0 * pi * radius)


# ---------------------------------------------------------------------------
# Faraday induction
# ---------------------------------------------------------------------------

def induced_emf_from_flux_rate(
    magnetic_flux_rate,
):
    """
    Faraday's law for one turn:

        emf = -dPhi_B/dt
    """
    return -magnetic_flux_rate


def induced_emf_from_flux_change(
    flux_initial,
    flux_final,
    time_initial,
    time_final,
):
    """
    Average induced EMF:

        emf = -(Phi_final - Phi_initial) / (t_final - t_initial)
    """
    dt = time_final - time_initial

    if dt == 0:
        raise ValueError("Time interval cannot be zero.")

    return -(flux_final - flux_initial) / dt


def induced_emf_n_turns(
    turns,
    magnetic_flux_rate,
):
    """
    emf = -N*dPhi_B/dt
    """
    return -turns * magnetic_flux_rate


# ---------------------------------------------------------------------------
# Magnetic flux
# ---------------------------------------------------------------------------

def magnetic_flux_from_field(
    magnetic_field,
    area,
    angle,
):
    """
    Phi_B = B*A*cos(theta)

    angle is measured between B and the surface normal.
    """
    return magnetic_field * area * cosine(angle)


def magnetic_flux_vector(
    magnetic_field_vector,
    area_vector,
):
    """
    Phi_B = B dot A
    """
    return dot_product(
        magnetic_field_vector,
        area_vector,
    )


# ---------------------------------------------------------------------------
# Electric flux
# ---------------------------------------------------------------------------

def electric_flux_from_field(
    electric_field,
    area,
    angle,
):
    """
    Phi_E = E*A*cos(theta)
    """
    return electric_field * area * cosine(angle)


def electric_flux_vector(
    electric_field_vector,
    area_vector,
):
    """
    Phi_E = E dot A
    """
    return dot_product(
        electric_field_vector,
        area_vector,
    )


# ---------------------------------------------------------------------------
# Electromagnetic wave relations
# ---------------------------------------------------------------------------

def electromagnetic_wave_speed(
    permeability=MU_0,
    permittivity=EPSILON_0,
):
    """
    v = 1/sqrt(mu*epsilon)
    """
    return 1.0 / square_root(
        permeability * permittivity
    )


def wavelength_from_frequency(
    frequency,
    wave_speed=C,
):
    """
    lambda = v/f
    """
    if frequency == 0:
        raise ValueError("Frequency cannot be zero.")

    return wave_speed / frequency


def frequency_from_wavelength(
    wavelength,
    wave_speed=C,
):
    """
    f = v/lambda
    """
    if wavelength == 0:
        raise ValueError("Wavelength cannot be zero.")

    return wave_speed / wavelength


def electric_field_from_magnetic_field(
    magnetic_field,
    wave_speed=C,
):
    """
    Plane electromagnetic wave relation:

        E = vB
    """
    return wave_speed * magnetic_field


def magnetic_field_from_electric_field(
    electric_field,
    wave_speed=C,
):
    """
    Plane electromagnetic wave relation:

        B = E/v
    """
    if wave_speed == 0:
        raise ValueError("Wave speed cannot be zero.")

    return electric_field / wave_speed


# ---------------------------------------------------------------------------
# Poynting vector
# ---------------------------------------------------------------------------

def poynting_vector(
    electric_field_vector,
    magnetic_field_vector,
):
    """
    S = (1/mu) * (E x B)
    """
    return scalar_vector(
        1.0 / MU_0,
        cross_product(
            electric_field_vector,
            magnetic_field_vector,
        ),
    )


def poynting_vector_magnitude(
    electric_field,
    magnetic_field,
    permeability=MU_0,
):
    """
    |S| = E*B/mu

    for perpendicular E and B.
    """
    return (
        electric_field
        * magnetic_field
        / permeability
    )


# ---------------------------------------------------------------------------
# Electromagnetic energy density
# ---------------------------------------------------------------------------

def electric_energy_density(
    electric_field,
    permittivity=EPSILON_0,
):
    """
    u_E = 1/2 * epsilon * E^2
    """
    return 0.5 * permittivity * electric_field ** 2


def magnetic_energy_density(
    magnetic_field,
    permeability=MU_0,
):
    """
    u_B = B^2/(2*mu)
    """
    return (
        magnetic_field ** 2
        / (2.0 * permeability)
    )


def electromagnetic_energy_density(
    electric_field,
    magnetic_field,
    permittivity=EPSILON_0,
    permeability=MU_0,
):
    """
    Total electromagnetic energy density:

        u = 1/2 epsilon E^2 + B^2/(2mu)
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


# ---------------------------------------------------------------------------
# Vacuum wave impedance
# ---------------------------------------------------------------------------

def vacuum_wave_impedance(
    permeability=MU_0,
    permittivity=EPSILON_0,
):
    """
    Z = sqrt(mu/epsilon)
    """
    return square_root(
        permeability / permittivity
    )
