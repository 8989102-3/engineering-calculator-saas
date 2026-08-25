"""
Classical Mechanics — Statics & Equilibrium

Fundamental particle and rigid-body statics relations.

All calculations use SI units unless explicitly stated.

Force:
    N

Moment / torque:
    N·m

Angles:
    degrees
"""


import math


def force_components(
    force: float,
    angle: float,
) -> tuple[float, float]:
    """
    Resolve a 2D force into Cartesian components.

        F_x = F cos(θ)
        F_y = F sin(θ)

    angle is measured counterclockwise from
    the positive x-axis.
    """

    if force < 0:
        raise ValueError(
            "Force magnitude cannot be negative."
        )

    theta = math.radians(angle)

    return (
        force * math.cos(theta),
        force * math.sin(theta),
    )


def resultant_force_2d(
    force_x: float,
    force_y: float,
) -> float:
    """
    Magnitude of a 2D resultant force:

        F_R = sqrt(F_x² + F_y²)
    """

    return math.hypot(
        force_x,
        force_y,
    )


def resultant_force_angle_2d(
    force_x: float,
    force_y: float,
) -> float:
    """
    Direction of a 2D resultant force:

        θ = atan2(F_y, F_x)

    Returns degrees measured counterclockwise
    from the positive x-axis.
    """

    return math.degrees(
        math.atan2(
            force_y,
            force_x,
        )
    )


def net_force_2d(
    *forces: tuple[float, float],
) -> tuple[float, float]:
    """
    Vector sum of multiple 2D forces.

    Each force is supplied as:

        (F_x, F_y)
    """

    force_x = sum(
        force[0]
        for force in forces
    )

    force_y = sum(
        force[1]
        for force in forces
    )

    return (
        force_x,
        force_y,
    )


def equilibrium_force_2d(
    *forces: tuple[float, float],
) -> tuple[float, float]:
    """
    Required balancing force for translational
    equilibrium:

        ΣF = 0

    Therefore:

        F_balance = -ΣF
    """

    net_x, net_y = net_force_2d(
        *forces
    )

    return (
        -net_x,
        -net_y,
    )


def moment_from_perpendicular_force(
    force: float,
    lever_arm: float,
) -> float:
    """
    Moment produced by a force perpendicular
    to the lever arm:

        M = Fd
    """

    if lever_arm < 0:
        raise ValueError(
            "Lever arm cannot be negative."
        )

    return force * lever_arm


def moment_from_force_at_angle(
    force: float,
    lever_arm: float,
    angle: float,
) -> float:
    """
    Moment produced by a force at an angle:

        M = rF sin(θ)

    Positive/negative sign is determined by
    the supplied angle convention.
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


def net_moment(
    *moments: float,
) -> float:
    """
    Algebraic sum of moments about a chosen point:

        ΣM = ΣM_i
    """

    return sum(moments)


def equilibrium_moment(
    *moments: float,
) -> float:
    """
    Required balancing moment for rotational
    equilibrium:

        ΣM = 0

    Therefore:

        M_balance = -ΣM
    """

    return -net_moment(
        *moments
    )


def two_force_equilibrium_force(
    known_force: float,
) -> float:
    """
    Magnitude of the second force in a simple
    two-force equilibrium system:

        F_1 + F_2 = 0

    The returned value is the algebraic balancing
    force.
    """

    return -known_force


def balancing_force_magnitude(
    force_x: float,
    force_y: float,
) -> float:
    """
    Magnitude of the force required to balance
    a resultant force:

        F_balance = sqrt(F_x² + F_y²)
    """

    return resultant_force_2d(
        force_x,
        force_y,
    )


def center_of_mass_position_1d(
    mass_1: float,
    position_1: float,
    mass_2: float,
    position_2: float,
) -> float:
    """
    Center of mass for two point masses in one
    dimension:

        x_cm =
        (m₁x₁ + m₂x₂) / (m₁ + m₂)
    """

    if mass_1 < 0 or mass_2 < 0:
        raise ValueError(
            "Masses cannot be negative."
        )

    total_mass = mass_1 + mass_2

    if total_mass <= 0:
        raise ValueError(
            "Total mass must be greater than zero."
        )

    return (
        mass_1 * position_1
        + mass_2 * position_2
    ) / total_mass
