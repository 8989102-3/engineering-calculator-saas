"""
Classical Mechanics — Kinematics

Core one-dimensional and projectile-motion relations.

All calculations use SI units unless explicitly stated otherwise.
"""

import math


def velocity_from_displacement_time(
    displacement: float,
    time: float,
) -> float:
    """Average velocity: v = Δx / Δt."""

    if time == 0:
        raise ValueError("Time must be non-zero.")

    return displacement / time


def acceleration_from_velocity_change(
    velocity_initial: float,
    velocity_final: float,
    time: float,
) -> float:
    """Average acceleration: a = (v_f - v_i) / Δt."""

    if time == 0:
        raise ValueError("Time must be non-zero.")

    return (
        velocity_final - velocity_initial
    ) / time


def displacement_constant_acceleration(
    velocity_initial: float,
    acceleration: float,
    time: float,
) -> float:
    """Displacement: Δx = v_i t + 1/2 a t²."""

    return (
        velocity_initial * time
        + 0.5 * acceleration * time**2
    )


def final_velocity_constant_acceleration(
    velocity_initial: float,
    acceleration: float,
    time: float,
) -> float:
    """Final velocity: v_f = v_i + at."""

    return (
        velocity_initial
        + acceleration * time
    )


def final_velocity_from_displacement(
    velocity_initial: float,
    acceleration: float,
    displacement: float,
) -> float:
    """Final velocity from v_f² = v_i² + 2aΔx."""

    value = (
        velocity_initial**2
        + 2 * acceleration * displacement
    )

    if value < 0:
        raise ValueError(
            "No real final velocity exists for "
            "the supplied inputs."
        )

    return math.sqrt(value)


def projectile_range(
    initial_velocity: float,
    launch_angle: float,
    gravity: float = 9.80665,
) -> float:
    """
    Projectile range when launch and landing
    elevations are equal.

    R = v₀² sin(2θ) / g

    launch_angle is in degrees.
    """

    if initial_velocity < 0:
        raise ValueError(
            "Initial velocity cannot be negative."
        )

    if gravity <= 0:
        raise ValueError(
            "Gravity must be positive."
        )

    theta = math.radians(launch_angle)

    return (
        initial_velocity**2
        * math.sin(2 * theta)
        / gravity
    )


def projectile_max_height(
    initial_velocity: float,
    launch_angle: float,
    gravity: float = 9.80665,
) -> float:
    """
    Maximum projectile height above
    the launch point.

    H = v₀² sin²(θ) / (2g)
    """

    if initial_velocity < 0:
        raise ValueError(
            "Initial velocity cannot be negative."
        )

    if gravity <= 0:
        raise ValueError(
            "Gravity must be positive."
        )

    theta = math.radians(launch_angle)

    return (
        initial_velocity**2
        * math.sin(theta)**2
        / (2 * gravity)
    )


def projectile_time_of_flight(
    initial_velocity: float,
    launch_angle: float,
    gravity: float = 9.80665,
) -> float:
    """
    Time of flight when launch and landing
    elevations are equal.

    T = 2v₀ sin(θ) / g
    """

    if initial_velocity < 0:
        raise ValueError(
            "Initial velocity cannot be negative."
        )

    if gravity <= 0:
        raise ValueError(
            "Gravity must be positive."
        )

    theta = math.radians(launch_angle)

    return (
        2
        * initial_velocity
        * math.sin(theta)
        / gravity
    )
