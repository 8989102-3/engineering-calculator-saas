"""
Classical Mechanics — Newtonian Mechanics

Fundamental Newtonian force relations.

All calculations use SI units unless explicitly stated otherwise.

Conventions
-----------
Force is measured in newtons (N).
Mass is measured in kilograms (kg).
Acceleration is measured in m/s².
Gravity is measured in m/s².
Coefficient of friction is dimensionless.
"""


def force_from_mass_acceleration(
    mass: float,
    acceleration: float,
) -> float:
    """
    Newton's second law:

        F = ma
    """

    if mass < 0:
        raise ValueError(
            "Mass cannot be negative."
        )

    return mass * acceleration


def acceleration_from_force(
    force: float,
    mass: float,
) -> float:
    """
    Newton's second law rearranged:

        a = F / m
    """

    if mass <= 0:
        raise ValueError(
            "Mass must be greater than zero."
        )

    return force / mass


def mass_from_force_acceleration(
    force: float,
    acceleration: float,
) -> float:
    """
    Newton's second law rearranged:

        m = F / a
    """

    if acceleration == 0:
        raise ValueError(
            "Acceleration must be non-zero."
        )

    mass = force / acceleration

    if mass < 0:
        raise ValueError(
            "The supplied force and acceleration "
            "produce a negative mass."
        )

    return mass


def weight(
    mass: float,
    gravity: float = 9.80665,
) -> float:
    """
    Gravitational force near a planetary surface:

        W = mg
    """

    if mass < 0:
        raise ValueError(
            "Mass cannot be negative."
        )

    if gravity < 0:
        raise ValueError(
            "Gravity cannot be negative."
        )

    return mass * gravity


def normal_force_horizontal(
    mass: float,
    gravity: float = 9.80665,
) -> float:
    """
    Normal reaction for an object on a horizontal
    surface with no vertical acceleration:

        N = mg
    """

    return weight(
        mass=mass,
        gravity=gravity,
    )


def kinetic_friction(
    coefficient_kinetic: float,
    normal_force: float,
) -> float:
    """
    Kinetic friction magnitude:

        F_k = μ_k N
    """

    if coefficient_kinetic < 0:
        raise ValueError(
            "The kinetic friction coefficient "
            "cannot be negative."
        )

    if normal_force < 0:
        raise ValueError(
            "Normal force cannot be negative."
        )

    return (
        coefficient_kinetic
        * normal_force
    )


def maximum_static_friction(
    coefficient_static: float,
    normal_force: float,
) -> float:
    """
    Maximum static friction magnitude:

        F_s,max = μ_s N
    """

    if coefficient_static < 0:
        raise ValueError(
            "The static friction coefficient "
            "cannot be negative."
        )

    if normal_force < 0:
        raise ValueError(
            "Normal force cannot be negative."
        )

    return (
        coefficient_static
        * normal_force
    )


def net_force_collinear(
    *forces: float,
) -> float:
    """
    Algebraic net force for collinear forces.

    Positive values represent one chosen positive
    direction; negative values represent the opposite
    direction.

        F_net = ΣF_i
    """

    return sum(forces)


def acceleration_from_collinear_forces(
    mass: float,
    *forces: float,
) -> float:
    """
    Acceleration produced by multiple collinear forces:

        a = ΣF / m
    """

    if mass <= 0:
        raise ValueError(
            "Mass must be greater than zero."
        )

    return (
        net_force_collinear(*forces)
        / mass
    )
