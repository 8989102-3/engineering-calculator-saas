"""
Classical Mechanics — Gravity & Orbital Mechanics

Newtonian gravitational and basic circular-orbit relations.

SI units are used throughout.

Mass:
    kg

Distance:
    m

Force:
    N

Gravitational acceleration:
    m/s²

Potential:
    J/kg

Potential energy:
    J

Velocity:
    m/s

Orbital period:
    s
"""

import math


G = 6.67430e-11


def gravitational_force(
    mass_1: float,
    mass_2: float,
    distance: float,
    gravitational_constant: float = G,
) -> float:
    """
    Newton's universal law of gravitation:

        F = G m₁m₂ / r²
    """

    if mass_1 < 0 or mass_2 < 0:
        raise ValueError(
            "Masses cannot be negative."
        )

    if distance <= 0:
        raise ValueError(
            "Distance must be greater than zero."
        )

    if gravitational_constant <= 0:
        raise ValueError(
            "Gravitational constant must be positive."
        )

    return (
        gravitational_constant
        * mass_1
        * mass_2
        / distance**2
    )


def gravitational_acceleration(
    source_mass: float,
    distance: float,
    gravitational_constant: float = G,
) -> float:
    """
    Gravitational field magnitude:

        g = GM / r²
    """

    if source_mass < 0:
        raise ValueError(
            "Source mass cannot be negative."
        )

    if distance <= 0:
        raise ValueError(
            "Distance must be greater than zero."
        )

    return (
        gravitational_constant
        * source_mass
        / distance**2
    )


def surface_gravity(
    mass: float,
    radius: float,
    gravitational_constant: float = G,
) -> float:
    """
    Surface gravitational acceleration:

        g = GM / R²
    """

    return gravitational_acceleration(
        source_mass=mass,
        distance=radius,
        gravitational_constant=gravitational_constant,
    )


def gravitational_potential(
    source_mass: float,
    distance: float,
    gravitational_constant: float = G,
) -> float:
    """
    Gravitational potential per unit mass:

        φ = -GM / r
    """

    if source_mass < 0:
        raise ValueError(
            "Source mass cannot be negative."
        )

    if distance <= 0:
        raise ValueError(
            "Distance must be greater than zero."
        )

    return (
        -gravitational_constant
        * source_mass
        / distance
    )


def gravitational_potential_energy(
    mass: float,
    source_mass: float,
    distance: float,
    gravitational_constant: float = G,
) -> float:
    """
    Gravitational potential energy with zero
    potential energy at infinity:

        U = -GmM / r
    """

    if mass < 0 or source_mass < 0:
        raise ValueError(
            "Masses cannot be negative."
        )

    if distance <= 0:
        raise ValueError(
            "Distance must be greater than zero."
        )

    return (
        -gravitational_constant
        * mass
        * source_mass
        / distance
    )


def orbital_velocity(
    central_mass: float,
    orbital_radius: float,
    gravitational_constant: float = G,
) -> float:
    """
    Circular orbital velocity:

        v = sqrt(GM / r)
    """

    if central_mass < 0:
        raise ValueError(
            "Central mass cannot be negative."
        )

    if orbital_radius <= 0:
        raise ValueError(
            "Orbital radius must be greater than zero."
        )

    return math.sqrt(
        gravitational_constant
        * central_mass
        / orbital_radius
    )


def escape_velocity(
    central_mass: float,
    distance: float,
    gravitational_constant: float = G,
) -> float:
    """
    Escape velocity from distance r:

        v_escape = sqrt(2GM / r)
    """

    if central_mass < 0:
        raise ValueError(
            "Central mass cannot be negative."
        )

    if distance <= 0:
        raise ValueError(
            "Distance must be greater than zero."
        )

    return math.sqrt(
        2
        * gravitational_constant
        * central_mass
        / distance
    )


def circular_orbital_period(
    central_mass: float,
    orbital_radius: float,
    gravitational_constant: float = G,
) -> float:
    """
    Circular orbital period:

        T = 2π sqrt(r³ / GM)
    """

    if central_mass <= 0:
        raise ValueError(
            "Central mass must be greater than zero."
        )

    if orbital_radius <= 0:
        raise ValueError(
            "Orbital radius must be greater than zero."
        )

    return (
        2
        * math.pi
        * math.sqrt(
            orbital_radius**3
            / (
                gravitational_constant
                * central_mass
            )
        )
    )


def orbital_radius_from_period(
    central_mass: float,
    period: float,
    gravitational_constant: float = G,
) -> float:
    """
    Orbital radius from circular orbital period:

        r = [GM T² / (4π²)]^(1/3)
    """

    if central_mass <= 0:
        raise ValueError(
            "Central mass must be greater than zero."
        )

    if period <= 0:
        raise ValueError(
            "Period must be greater than zero."
        )

    return (
        gravitational_constant
        * central_mass
        * period**2
        / (4 * math.pi**2)
    ) ** (1 / 3)
