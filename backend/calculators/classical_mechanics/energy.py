"""
Classical Mechanics — Work, Energy & Power

Fundamental work-energy relations.

All calculations use SI units unless explicitly stated otherwise.

Energy and work are measured in joules (J).
Power is measured in watts (W).
Force is measured in newtons (N).
Distance is measured in metres (m).
"""

import math


def work_constant_force(
    force: float,
    displacement: float,
) -> float:
    """
    Work when force and displacement are parallel:

        W = F Δx
    """

    return force * displacement


def work_at_angle(
    force: float,
    displacement: float,
    angle: float,
) -> float:
    """
    Work performed by a constant force at an angle:

        W = F Δx cos(θ)

    angle is measured in degrees.
    """

    return (
        force
        * displacement
        * math.cos(math.radians(angle))
    )


def kinetic_energy(
    mass: float,
    velocity: float,
) -> float:
    """
    Translational kinetic energy:

        KE = 1/2 mv²
    """

    if mass < 0:
        raise ValueError(
            "Mass cannot be negative."
        )

    return 0.5 * mass * velocity**2


def gravitational_potential_energy(
    mass: float,
    height: float,
    gravity: float = 9.80665,
) -> float:
    """
    Gravitational potential energy near a
    planetary surface:

        PE = mgh
    """

    if mass < 0:
        raise ValueError(
            "Mass cannot be negative."
        )

    if gravity < 0:
        raise ValueError(
            "Gravity cannot be negative."
        )

    return mass * gravity * height


def elastic_potential_energy(
    spring_constant: float,
    displacement: float,
) -> float:
    """
    Elastic potential energy stored in an ideal spring:

        PE_s = 1/2 kx²
    """

    if spring_constant < 0:
        raise ValueError(
            "Spring constant cannot be negative."
        )

    return (
        0.5
        * spring_constant
        * displacement**2
    )


def mechanical_energy(
    kinetic: float,
    potential: float,
) -> float:
    """
    Total mechanical energy:

        E_mech = KE + PE
    """

    return kinetic + potential


def power_from_work(
    work: float,
    time: float,
) -> float:
    """
    Average power:

        P = W / Δt
    """

    if time <= 0:
        raise ValueError(
            "Time must be greater than zero."
        )

    return work / time


def power_from_force_velocity(
    force: float,
    velocity: float,
) -> float:
    """
    Instantaneous power when force and velocity
    are parallel:

        P = Fv
    """

    return force * velocity


def power_from_force_velocity_at_angle(
    force: float,
    velocity: float,
    angle: float,
) -> float:
    """
    Power when force and velocity form an angle:

        P = Fv cos(θ)

    angle is measured in degrees.
    """

    return (
        force
        * velocity
        * math.cos(math.radians(angle))
    )


def work_energy_theorem(
    initial_kinetic_energy: float,
    final_kinetic_energy: float,
) -> float:
    """
    Net work-energy theorem:

        W_net = KE_f - KE_i
    """

    return (
        final_kinetic_energy
        - initial_kinetic_energy
    )


def final_kinetic_energy_from_work(
    initial_kinetic_energy: float,
    net_work: float,
) -> float:
    """
    Rearranged work-energy theorem:

        KE_f = KE_i + W_net
    """

    final_energy = (
        initial_kinetic_energy
        + net_work
    )

    if final_energy < 0:
        raise ValueError(
            "Final kinetic energy cannot be negative."
        )

    return final_energy
