"""
Classical Mechanics — Rotational Mechanics

Fundamental rotational dynamics relations.

All calculations use SI units unless explicitly stated.

Torque:
    N·m

Moment of inertia:
    kg·m²

Angular velocity:
    rad/s

Angular acceleration:
    rad/s²

Angular momentum:
    kg·m²/s

Rotational energy:
    J

Rotational power:
    W
"""

import math


def torque_from_force(
    force: float,
    lever_arm: float,
) -> float:
    """
    Torque when force is perpendicular to the
    lever arm:

        τ = rF
    """

    if lever_arm < 0:
        raise ValueError(
            "Lever arm cannot be negative."
        )

    return force * lever_arm


def torque_at_angle(
    force: float,
    lever_arm: float,
    angle: float,
) -> float:
    """
    Torque for a force applied at an angle:

        τ = rF sin(θ)

    angle is measured in degrees.
    """

    if lever_arm < 0:
        raise ValueError(
            "Lever arm cannot be negative."
        )

    return (
        lever_arm
        * force
        * math.sin(math.radians(angle))
    )


def angular_acceleration_from_torque(
    torque: float,
    moment_of_inertia: float,
) -> float:
    """
    Rotational equivalent of Newton's second law:

        τ = Iα

    Therefore:

        α = τ / I
    """

    if moment_of_inertia <= 0:
        raise ValueError(
            "Moment of inertia must be greater than zero."
        )

    return torque / moment_of_inertia


def torque_from_angular_acceleration(
    moment_of_inertia: float,
    angular_acceleration: float,
) -> float:
    """
    Rotational equivalent of F = ma:

        τ = Iα
    """

    if moment_of_inertia < 0:
        raise ValueError(
            "Moment of inertia cannot be negative."
        )

    return (
        moment_of_inertia
        * angular_acceleration
    )


def point_mass_moment_of_inertia(
    mass: float,
    radius: float,
) -> float:
    """
    Moment of inertia of a point mass:

        I = mr²
    """

    if mass < 0:
        raise ValueError(
            "Mass cannot be negative."
        )

    if radius < 0:
        raise ValueError(
            "Radius cannot be negative."
        )

    return mass * radius**2


def rotational_kinetic_energy(
    moment_of_inertia: float,
    angular_velocity: float,
) -> float:
    """
    Rotational kinetic energy:

        KE_rot = 1/2 Iω²
    """

    if moment_of_inertia < 0:
        raise ValueError(
            "Moment of inertia cannot be negative."
        )

    return (
        0.5
        * moment_of_inertia
        * angular_velocity**2
    )


def angular_momentum(
    moment_of_inertia: float,
    angular_velocity: float,
) -> float:
    """
    Angular momentum for a rigid body rotating
    about a fixed axis:

        L = Iω
    """

    if moment_of_inertia < 0:
        raise ValueError(
            "Moment of inertia cannot be negative."
        )

    return (
        moment_of_inertia
        * angular_velocity
    )


def rotational_work(
    torque: float,
    angular_displacement: float,
) -> float:
    """
    Work performed by constant torque:

        W = τθ

    Angular displacement is in radians.
    """

    return (
        torque
        * angular_displacement
    )


def rotational_power(
    torque: float,
    angular_velocity: float,
) -> float:
    """
    Rotational power:

        P = τω
    """

    return (
        torque
        * angular_velocity
    )


def angular_displacement_constant_acceleration(
    angular_velocity_initial: float,
    angular_acceleration: float,
    time: float,
) -> float:
    """
    Angular displacement under constant angular
    acceleration:

        θ = ω_i t + 1/2 αt²
    """

    if time < 0:
        raise ValueError(
            "Time cannot be negative."
        )

    return (
        angular_velocity_initial * time
        + 0.5
        * angular_acceleration
        * time**2
    )


def angular_velocity_constant_acceleration(
    angular_velocity_initial: float,
    angular_acceleration: float,
    time: float,
) -> float:
    """
    Angular velocity under constant angular
    acceleration:

        ω_f = ω_i + αt
    """

    if time < 0:
        raise ValueError(
            "Time cannot be negative."
        )

    return (
        angular_velocity_initial
        + angular_acceleration * time
    )


def angular_velocity_from_displacement(
    angular_velocity_initial: float,
    angular_acceleration: float,
    angular_displacement: float,
) -> float:
    """
    Rotational kinematic relation:

        ω_f² = ω_i² + 2αθ

    Returns the positive mathematical branch.
    """

    value = (
        angular_velocity_initial**2
        + 2
        * angular_acceleration
        * angular_displacement
    )

    if value < 0:
        raise ValueError(
            "No real final angular velocity exists "
            "for the supplied inputs."
        )

    return math.sqrt(value)


def angular_impulse(
    torque: float,
    time: float,
) -> float:
    """
    Angular impulse:

        J_angular = τ Δt

    It equals the change in angular momentum
    for constant torque.
    """

    if time < 0:
        raise ValueError(
            "Time cannot be negative."
        )

    return torque * time


def angular_momentum_change(
    initial_angular_momentum: float,
    final_angular_momentum: float,
) -> float:
    """
    Change in angular momentum:

        ΔL = L_f - L_i
    """

    return (
        final_angular_momentum
        - initial_angular_momentum
    )
