"""
Classical Mechanics — Momentum & Impulse

Linear momentum, impulse, and one-dimensional
momentum-conservation relations.

All calculations use SI units unless explicitly stated.

Momentum is measured in kg·m/s.
Impulse is measured in N·s.
Force is measured in N.
"""


def linear_momentum(
    mass: float,
    velocity: float,
) -> float:
    """
    Linear momentum:

        p = mv
    """

    if mass < 0:
        raise ValueError(
            "Mass cannot be negative."
        )

    return mass * velocity


def impulse(
    force: float,
    time: float,
) -> float:
    """
    Impulse for constant force:

        J = F Δt
    """

    if time < 0:
        raise ValueError(
            "Time interval cannot be negative."
        )

    return force * time


def average_force_from_impulse(
    impulse_value: float,
    time: float,
) -> float:
    """
    Average force from impulse:

        F_avg = J / Δt
    """

    if time <= 0:
        raise ValueError(
            "Time interval must be greater than zero."
        )

    return impulse_value / time


def final_velocity_from_impulse(
    mass: float,
    initial_velocity: float,
    impulse_value: float,
) -> float:
    """
    Impulse-momentum theorem:

        J = Δp

        J = m(v_f - v_i)

    Therefore:

        v_f = v_i + J/m
    """

    if mass <= 0:
        raise ValueError(
            "Mass must be greater than zero."
        )

    return (
        initial_velocity
        + impulse_value / mass
    )


def momentum_change(
    initial_momentum: float,
    final_momentum: float,
) -> float:
    """
    Change in momentum:

        Δp = p_f - p_i
    """

    return (
        final_momentum
        - initial_momentum
    )


def conserved_total_momentum(
    *momenta: float,
) -> float:
    """
    Total momentum of a one-dimensional system:

        p_total = Σp_i
    """

    return sum(momenta)


def two_body_conservation_final_velocity(
    mass_1: float,
    initial_velocity_1: float,
    mass_2: float,
    initial_velocity_2: float,
    final_velocity_2: float,
) -> float:
    """
    Solve one-dimensional momentum conservation
    for body 1's final velocity:

        m1 u1 + m2 u2
        =
        m1 v1 + m2 v2

    Therefore:

        v1 =
        (m1 u1 + m2 u2 - m2 v2) / m1
    """

    if mass_1 <= 0:
        raise ValueError(
            "Mass 1 must be greater than zero."
        )

    if mass_2 < 0:
        raise ValueError(
            "Mass 2 cannot be negative."
        )

    initial_total = (
        mass_1 * initial_velocity_1
        + mass_2 * initial_velocity_2
    )

    return (
        initial_total
        - mass_2 * final_velocity_2
    ) / mass_1


def perfectly_inelastic_collision_velocity(
    mass_1: float,
    velocity_1: float,
    mass_2: float,
    velocity_2: float,
) -> float:
    """
    Final velocity after a perfectly inelastic
    collision where the two bodies move together:

        v_f =
        (m1 v1 + m2 v2) / (m1 + m2)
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
        mass_1 * velocity_1
        + mass_2 * velocity_2
    ) / total_mass


def center_of_mass_velocity(
    mass_1: float,
    velocity_1: float,
    mass_2: float,
    velocity_2: float,
) -> float:
    """
    Center-of-mass velocity for two bodies:

        v_cm =
        (m1 v1 + m2 v2) / (m1 + m2)
    """

    return perfectly_inelastic_collision_velocity(
        mass_1=mass_1,
        velocity_1=velocity_1,
        mass_2=mass_2,
        velocity_2=velocity_2,
    )
