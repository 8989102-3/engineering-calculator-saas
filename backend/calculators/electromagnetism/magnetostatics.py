"""
Electromagnetism — Magnetostatics Foundation.

Phase 2 provides magnetic-field, magnetic-force, magnetic-flux,
and magnetic-dipole calculations.

The module intentionally uses the shared mathematics engine for
vector operations wherever appropriate.
"""

from math import pi, sin, cos

from backend.math_engine import (
    multiply,
    divide,
    square,
    square_root,
    sine,
    cosine,
    vector_magnitude,
    cross_product,
    dot_product,
)


MU_0 = 4.0 * pi * 1e-7


def magnetic_field_long_wire(current, distance):
    """
    Magnetic-field magnitude around an infinitely long straight wire.

        B = μ0 I / (2πr)

    Parameters
    ----------
    current : float
        Current in amperes.
    distance : float
        Radial distance from the wire in metres.

    Returns
    -------
    float
        Magnetic-field magnitude in tesla.
    """
    if distance <= 0:
        raise ValueError("distance must be greater than zero")

    return MU_0 * current / (2.0 * pi * distance)


def magnetic_field_biot_savart(current, length, distance, angle):
    """
    Biot-Savart magnetic-field magnitude for a simplified current element.

        B = μ0 / (4π) * I L sin(θ) / r²

    Parameters
    ----------
    current : float
        Current in amperes.
    length : float
        Current-element length in metres.
    distance : float
        Distance from the current element in metres.
    angle : float
        Angle between current element and observation direction in radians.

    Returns
    -------
    float
        Magnetic-field magnitude in tesla.
    """
    if distance <= 0:
        raise ValueError("distance must be greater than zero")

    return (
        MU_0
        / (4.0 * pi)
        * current
        * length
        * sin(angle)
        / (distance ** 2)
    )


def magnetic_force_moving_charge(
    charge,
    velocity,
    magnetic_field,
    angle,
):
    """
    Magnetic force magnitude on a moving charge.

        F = |q| v B sin(θ)

    Parameters
    ----------
    charge : float
        Charge in coulombs.
    velocity : float
        Particle speed in m/s.
    magnetic_field : float
        Magnetic-field magnitude in tesla.
    angle : float
        Angle between velocity and magnetic field in radians.

    Returns
    -------
    float
        Force magnitude in newtons.
    """
    return abs(charge) * velocity * magnetic_field * sin(angle)


def magnetic_force_current_wire(
    current,
    length,
    magnetic_field,
    angle,
):
    """
    Magnetic force on a straight current-carrying wire.

        F = I L B sin(θ)

    Parameters
    ----------
    current : float
        Current in amperes.
    length : float
        Wire length in metres.
    magnetic_field : float
        Magnetic-field magnitude in tesla.
    angle : float
        Angle between wire/current direction and magnetic field in radians.

    Returns
    -------
    float
        Force magnitude in newtons.
    """
    return current * length * magnetic_field * sin(angle)


def magnetic_flux(
    magnetic_field,
    area,
    angle,
):
    """
    Magnetic flux through a flat surface.

        Φ = B A cos(θ)

    Here θ is the angle between B and the surface normal.

    Returns
    -------
    float
        Magnetic flux in weber.
    """
    return magnetic_field * area * cos(angle)


def magnetic_dipole_moment(
    current,
    area,
):
    """
    Magnetic dipole moment of a single current loop.

        m = I A

    Returns
    -------
    float
        Magnetic dipole moment in A·m².
    """
    return current * area


def magnetic_dipole_torque(
    magnetic_moment,
    magnetic_field,
    angle,
):
    """
    Torque magnitude on a magnetic dipole.

        τ = m B sin(θ)

    Returns
    -------
    float
        Torque in N·m.
    """
    return magnetic_moment * magnetic_field * sin(angle)


def magnetic_dipole_potential_energy(
    magnetic_moment,
    magnetic_field,
    angle,
):
    """
    Potential energy of a magnetic dipole.

        U = -m B cos(θ)

    Returns
    -------
    float
        Energy in joules.
    """
    return -magnetic_moment * magnetic_field * cos(angle)


def solenoid_magnetic_field(
    turns_per_length,
    current,
):
    """
    Ideal long-solenoid magnetic field.

        B = μ0 n I

    Parameters
    ----------
    turns_per_length : float
        Number of turns per metre.
    current : float
        Current in amperes.

    Returns
    -------
    float
        Magnetic-field magnitude in tesla.
    """
    return MU_0 * turns_per_length * current


def toroid_magnetic_field(
    turns,
    current,
    radius,
):
    """
    Ideal toroidal magnetic field.

        B = μ0 N I / (2πr)

    Returns
    -------
    float
        Magnetic-field magnitude in tesla.
    """
    if radius <= 0:
        raise ValueError("radius must be greater than zero")

    return MU_0 * turns * current / (2.0 * pi * radius)


def magnetic_force_vector(
    charge,
    velocity_vector,
    magnetic_field_vector,
):
    """
    Lorentz magnetic-force vector.

        F = q (v × B)

    Parameters
    ----------
    charge : float
        Charge in coulombs.
    velocity_vector : sequence
        Velocity vector in m/s.
    magnetic_field_vector : sequence
        Magnetic-field vector in tesla.

    Returns
    -------
    list
        Magnetic-force vector in newtons.
    """
    return [
        charge * component
        for component in cross_product(
            velocity_vector,
            magnetic_field_vector,
        )
    ]
