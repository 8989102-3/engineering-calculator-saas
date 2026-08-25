"""
Classical Mechanics — Circular Motion

Uniform circular motion relations.

All calculations use SI units unless explicitly stated.

Parameters
----------
radius:
    metres (m)

velocity:
    metres per second (m/s)

angular_velocity:
    radians per second (rad/s)

period:
    seconds (s)

frequency:
    hertz (Hz)

mass:
    kilograms (kg)

force:
    newtons (N)
"""


import math


def angular_velocity_from_period(
    period: float,
) -> float:
    """
    Angular velocity from period:

        ω = 2π / T
    """

    if period <= 0:
        raise ValueError(
            "Period must be greater than zero."
        )

    return 2 * math.pi / period


def angular_velocity_from_frequency(
    frequency: float,
) -> float:
    """
    Angular velocity from frequency:

        ω = 2πf
    """

    if frequency < 0:
        raise ValueError(
            "Frequency cannot be negative."
        )

    return 2 * math.pi * frequency


def frequency_from_period(
    period: float,
) -> float:
    """
    Frequency from period:

        f = 1 / T
    """

    if period <= 0:
        raise ValueError(
            "Period must be greater than zero."
        )

    return 1 / period


def period_from_frequency(
    frequency: float,
) -> float:
    """
    Period from frequency:

        T = 1 / f
    """

    if frequency <= 0:
        raise ValueError(
            "Frequency must be greater than zero."
        )

    return 1 / frequency


def tangential_velocity(
    radius: float,
    angular_velocity: float,
) -> float:
    """
    Tangential velocity:

        v = rω
    """

    if radius < 0:
        raise ValueError(
            "Radius cannot be negative."
        )

    return radius * angular_velocity


def centripetal_acceleration(
    velocity: float,
    radius: float,
) -> float:
    """
    Centripetal acceleration:

        a_c = v² / r
    """

    if radius <= 0:
        raise ValueError(
            "Radius must be greater than zero."
        )

    return velocity**2 / radius


def centripetal_acceleration_from_angular_velocity(
    radius: float,
    angular_velocity: float,
) -> float:
    """
    Equivalent centripetal acceleration relation:

        a_c = rω²
    """

    if radius < 0:
        raise ValueError(
            "Radius cannot be negative."
        )

    return (
        radius
        * angular_velocity**2
    )


def centripetal_force(
    mass: float,
    velocity: float,
    radius: float,
) -> float:
    """
    Centripetal force:

        F_c = mv² / r
    """

    if mass < 0:
        raise ValueError(
            "Mass cannot be negative."
        )

    if radius <= 0:
        raise ValueError(
            "Radius must be greater than zero."
        )

    return (
        mass
        * velocity**2
        / radius
    )


def centripetal_force_from_angular_velocity(
    mass: float,
    radius: float,
    angular_velocity: float,
) -> float:
    """
    Equivalent centripetal-force relation:

        F_c = mrω²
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
        * angular_velocity**2
    )


def radius_from_centripetal_acceleration(
    velocity: float,
    acceleration: float,
) -> float:
    """
    Radius from:

        a_c = v² / r

    Therefore:

        r = v² / a_c
    """

    if acceleration <= 0:
        raise ValueError(
            "Centripetal acceleration must be "
            "greater than zero."
        )

    return velocity**2 / acceleration


def radius_from_centripetal_force(
    mass: float,
    velocity: float,
    force: float,
) -> float:
    """
    Radius from:

        F_c = mv² / r

    Therefore:

        r = mv² / F_c
    """

    if mass < 0:
        raise ValueError(
            "Mass cannot be negative."
        )

    if force <= 0:
        raise ValueError(
            "Centripetal force must be "
            "greater than zero."
        )

    return (
        mass
        * velocity**2
        / force
    )


def period_from_radius_velocity(
    radius: float,
    velocity: float,
) -> float:
    """
    Period from circumference and tangential velocity:

        T = 2πr / v
    """

    if radius < 0:
        raise ValueError(
            "Radius cannot be negative."
        )

    if velocity <= 0:
        raise ValueError(
            "Velocity must be greater than zero."
        )

    return (
        2
        * math.pi
        * radius
        / velocity
    )


def frequency_from_radius_velocity(
    radius: float,
    velocity: float,
) -> float:
    """
    Frequency from radius and tangential velocity:

        f = v / (2πr)
    """

    if radius <= 0:
        raise ValueError(
            "Radius must be greater than zero."
        )

    return (
        velocity
        / (2 * math.pi * radius)
    )
