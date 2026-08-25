"""
Classical Mechanics — Advanced Rigid-Body Dynamics

Advanced rigid-body and rotational-dynamics relations.

SI units are used throughout.

Mass:
    kg

Distance:
    m

Force:
    N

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

Energy:
    J

Power:
    W
"""

import math


def composite_moment_of_inertia(
    moments_of_inertia: list[float],
) -> float:
    """
    Total moment of inertia of independent
    components about the same axis:

        I_total = Σ I_i
    """

    if not moments_of_inertia:
        raise ValueError(
            "At least one moment of inertia is required."
        )

    if any(
        moment < 0
        for moment in moments_of_inertia
    ):
        raise ValueError(
            "Moments of inertia cannot be negative."
        )

    return sum(moments_of_inertia)


def composite_moment_of_inertia_parallel_axis(
    masses: list[float],
    center_moments: list[float],
    distances: list[float],
) -> float:
    """
    Composite-body moment of inertia using the
    parallel-axis theorem for each component:

        I_total = Σ(I_i,cm + m_i d_i²)
    """

    if not (
        len(masses)
        == len(center_moments)
        == len(distances)
    ):
        raise ValueError(
            "All component lists must have "
            "the same length."
        )

    if not masses:
        raise ValueError(
            "At least one component is required."
        )

    if any(mass < 0 for mass in masses):
        raise ValueError(
            "Masses cannot be negative."
        )

    if any(
        moment < 0
        for moment in center_moments
    ):
        raise ValueError(
            "Moments of inertia cannot be negative."
        )

    if any(
        distance < 0
        for distance in distances
    ):
        raise ValueError(
            "Distances cannot be negative."
        )

    return sum(
        moment + mass * distance**2
        for mass, moment, distance
        in zip(
            masses,
            center_moments,
            distances,
        )
    )


def angular_momentum_with_external_torque(
    initial_angular_momentum: float,
    external_torque: float,
    time: float,
) -> float:
    """
    Angular impulse-momentum relation:

        L_f = L_i + τΔt

    for constant external torque.
    """

    if time < 0:
        raise ValueError(
            "Time cannot be negative."
        )

    return (
        initial_angular_momentum
        + external_torque * time
    )


def external_torque_from_angular_momentum_change(
    initial_angular_momentum: float,
    final_angular_momentum: float,
    time: float,
) -> float:
    """
    Average external torque from angular momentum
    change:

        τ_avg = ΔL / Δt
    """

    if time <= 0:
        raise ValueError(
            "Time must be greater than zero."
        )

    return (
        final_angular_momentum
        - initial_angular_momentum
    ) / time


def angular_acceleration_from_angular_velocities(
    initial_angular_velocity: float,
    final_angular_velocity: float,
    time: float,
) -> float:
    """
    Constant angular acceleration:

        α = (ω_f - ω_i) / t
    """

    if time <= 0:
        raise ValueError(
            "Time must be greater than zero."
        )

    return (
        final_angular_velocity
        - initial_angular_velocity
    ) / time


def rotational_equilibrium_condition(
    torques: list[float],
) -> float:
    """
    Net torque about an axis:

        Στ = Στ_i

    Rotational equilibrium requires:

        Στ = 0
    """

    if not torques:
        raise ValueError(
            "At least one torque is required."
        )

    return sum(torques)


def angular_momentum_from_point_mass(
    mass: float,
    radius: float,
    tangential_velocity: float,
) -> float:
    """
    Angular momentum of a point mass moving
    perpendicular to its radius:

        L = mrv
    """

    if mass < 0:
        raise ValueError(
            "Mass cannot be negative."
        )

    if radius < 0:
        raise ValueError(
            "Radius cannot be negative."
        )

    return (
        mass
        * radius
        * tangential_velocity
    )


def angular_momentum_from_point_mass_angular_velocity(
    mass: float,
    radius: float,
    angular_velocity: float,
) -> float:
    """
    Point-mass angular momentum:

        L = mr²ω
    """

    if mass < 0:
        raise ValueError(
            "Mass cannot be negative."
        )

    if radius < 0:
        raise ValueError(
            "Radius cannot be negative."
        )

    return (
        mass
        * radius**2
        * angular_velocity
    )


def rotational_work_from_energy_change(
    initial_rotational_energy: float,
    final_rotational_energy: float,
) -> float:
    """
    Work-energy relation:

        W = ΔK_rot

        W = K_f - K_i
    """

    return (
        final_rotational_energy
        - initial_rotational_energy
    )


def rotational_energy_from_angular_momentum(
    angular_momentum: float,
    moment_of_inertia: float,
) -> float:
    """
    Rotational kinetic energy expressed using
    angular momentum:

        K = L² / (2I)
    """

    if moment_of_inertia <= 0:
        raise ValueError(
            "Moment of inertia must be greater than zero."
        )

    return (
        angular_momentum**2
        / (2 * moment_of_inertia)
    )


def angular_velocity_from_angular_momentum(
    angular_momentum: float,
    moment_of_inertia: float,
) -> float:
    """
    Angular velocity from angular momentum:

        ω = L / I
    """

    if moment_of_inertia <= 0:
        raise ValueError(
            "Moment of inertia must be greater than zero."
        )

    return (
        angular_momentum
        / moment_of_inertia
    )


def rotational_power_from_energy_change(
    initial_energy: float,
    final_energy: float,
    time: float,
) -> float:
    """
    Average rotational power:

        P_avg = ΔE / Δt
    """

    if time <= 0:
        raise ValueError(
            "Time must be greater than zero."
        )

    return (
        final_energy
        - initial_energy
    ) / time


def rolling_force_from_acceleration(
    mass: float,
    acceleration: float,
) -> float:
    """
    Translational net force:

        F = ma
    """

    if mass < 0:
        raise ValueError(
            "Mass cannot be negative."
        )

    return mass * acceleration


def rolling_constraint_acceleration(
    angular_acceleration: float,
    radius: float,
) -> float:
    """
    Rolling-without-slipping acceleration constraint:

        a = Rα
    """

    if radius < 0:
        raise ValueError(
            "Radius cannot be negative."
        )

    return (
        radius
        * angular_acceleration
    )


def rolling_constraint_angular_acceleration(
    acceleration: float,
    radius: float,
) -> float:
    """
    Rolling-without-slipping angular acceleration:

        α = a/R
    """

    if radius <= 0:
        raise ValueError(
            "Radius must be greater than zero."
        )

    return acceleration / radius
