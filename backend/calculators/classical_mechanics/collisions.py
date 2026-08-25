"""
Classical Mechanics — Collisions & Center-of-Mass Dynamics

Advanced particle-system and one-dimensional collision
relations.

SI units are used throughout.

Mass:
    kg

Position:
    m

Velocity:
    m/s

Acceleration:
    m/s²

Momentum:
    kg·m/s

Energy:
    J

Coefficient of restitution:
    dimensionless
"""


def center_of_mass(
    masses: list[float],
    positions: list[float],
) -> float:
    """
    Center of mass for particles in one dimension:

        x_cm = Σ(m_i x_i) / Σm_i
    """

    if len(masses) != len(positions):
        raise ValueError(
            "Mass and position lists must have "
            "the same length."
        )

    if not masses:
        raise ValueError(
            "At least one particle is required."
        )

    if any(mass < 0 for mass in masses):
        raise ValueError(
            "Masses cannot be negative."
        )

    total_mass = sum(masses)

    if total_mass <= 0:
        raise ValueError(
            "Total mass must be greater than zero."
        )

    return sum(
        mass * position
        for mass, position
        in zip(masses, positions)
    ) / total_mass


def center_of_mass_velocity(
    masses: list[float],
    velocities: list[float],
) -> float:
    """
    Center-of-mass velocity:

        v_cm = Σ(m_i v_i) / Σm_i
    """

    if len(masses) != len(velocities):
        raise ValueError(
            "Mass and velocity lists must have "
            "the same length."
        )

    if not masses:
        raise ValueError(
            "At least one particle is required."
        )

    if any(mass < 0 for mass in masses):
        raise ValueError(
            "Masses cannot be negative."
        )

    total_mass = sum(masses)

    if total_mass <= 0:
        raise ValueError(
            "Total mass must be greater than zero."
        )

    return sum(
        mass * velocity
        for mass, velocity
        in zip(masses, velocities)
    ) / total_mass


def center_of_mass_acceleration(
    masses: list[float],
    accelerations: list[float],
) -> float:
    """
    Center-of-mass acceleration:

        a_cm = Σ(m_i a_i) / Σm_i
    """

    if len(masses) != len(accelerations):
        raise ValueError(
            "Mass and acceleration lists must have "
            "the same length."
        )

    if not masses:
        raise ValueError(
            "At least one particle is required."
        )

    if any(mass < 0 for mass in masses):
        raise ValueError(
            "Masses cannot be negative."
        )

    total_mass = sum(masses)

    if total_mass <= 0:
        raise ValueError(
            "Total mass must be greater than zero."
        )

    return sum(
        mass * acceleration
        for mass, acceleration
        in zip(masses, accelerations)
    ) / total_mass


def elastic_collision_velocity_1(
    mass_1: float,
    velocity_1: float,
    mass_2: float,
    velocity_2: float,
) -> float:
    """
    Final velocity of body 1 in a one-dimensional
    perfectly elastic collision:

        v1f =
        [(m1-m2)v1i + 2m2v2i] / (m1+m2)
    """

    if mass_1 <= 0 or mass_2 <= 0:
        raise ValueError(
            "Collision masses must be greater than zero."
        )

    return (
        (
            mass_1 - mass_2
        ) * velocity_1
        + 2 * mass_2 * velocity_2
    ) / (
        mass_1 + mass_2
    )


def elastic_collision_velocity_2(
    mass_1: float,
    velocity_1: float,
    mass_2: float,
    velocity_2: float,
) -> float:
    """
    Final velocity of body 2 in a one-dimensional
    perfectly elastic collision:

        v2f =
        [2m1v1i + (m2-m1)v2i] / (m1+m2)
    """

    if mass_1 <= 0 or mass_2 <= 0:
        raise ValueError(
            "Collision masses must be greater than zero."
        )

    return (
        2 * mass_1 * velocity_1
        + (
            mass_2 - mass_1
        ) * velocity_2
    ) / (
        mass_1 + mass_2
    )


def perfectly_inelastic_collision_velocity(
    mass_1: float,
    velocity_1: float,
    mass_2: float,
    velocity_2: float,
) -> float:
    """
    Common final velocity after a perfectly
    inelastic collision:

        vf =
        (m1v1 + m2v2) / (m1+m2)
    """

    if mass_1 <= 0 or mass_2 <= 0:
        raise ValueError(
            "Collision masses must be greater than zero."
        )

    return (
        mass_1 * velocity_1
        + mass_2 * velocity_2
    ) / (
        mass_1 + mass_2
    )


def coefficient_of_restitution(
    velocity_1_initial: float,
    velocity_2_initial: float,
    velocity_1_final: float,
    velocity_2_final: float,
) -> float:
    """
    Coefficient of restitution for a 1D collision:

        e =
        (v2f-v1f)/(v1i-v2i)

    The velocity ordering assumes body 1 approaches
    body 2 along the positive collision axis.
    """

    denominator = (
        velocity_1_initial
        - velocity_2_initial
    )

    if denominator == 0:
        raise ValueError(
            "Initial relative velocity cannot be zero."
        )

    return (
        velocity_2_final
        - velocity_1_final
    ) / denominator


def final_velocity_from_restitution(
    mass_1: float,
    velocity_1_initial: float,
    mass_2: float,
    velocity_2_initial: float,
    restitution: float,
) -> tuple[float, float]:
    """
    Final velocities for a 1D collision using
    momentum conservation and coefficient of
    restitution.

    Momentum:

        m1v1i + m2v2i
        =
        m1v1f + m2v2f

    Restitution:

        v2f - v1f
        =
        e(v1i-v2i)

    Returns:

        (v1f, v2f)
    """

    if mass_1 <= 0 or mass_2 <= 0:
        raise ValueError(
            "Collision masses must be greater than zero."
        )

    if restitution < 0:
        raise ValueError(
            "Coefficient of restitution cannot be negative."
        )

    relative_velocity = (
        velocity_1_initial
        - velocity_2_initial
    )

    center_of_mass_velocity = (
        mass_1 * velocity_1_initial
        + mass_2 * velocity_2_initial
    ) / (
        mass_1 + mass_2
    )

    velocity_1_final = (
        center_of_mass_velocity
        - (
            mass_2
            / (mass_1 + mass_2)
        )
        * restitution
        * relative_velocity
    )

    velocity_2_final = (
        center_of_mass_velocity
        + (
            mass_1
            / (mass_1 + mass_2)
        )
        * restitution
        * relative_velocity
    )

    return (
        velocity_1_final,
        velocity_2_final,
    )


def collision_impulse(
    mass: float,
    initial_velocity: float,
    final_velocity: float,
) -> float:
    """
    Impulse from momentum change:

        J = Δp
          = m(vf-vi)
    """

    if mass < 0:
        raise ValueError(
            "Mass cannot be negative."
        )

    return (
        mass
        * (
            final_velocity
            - initial_velocity
        )
    )


def kinetic_energy(
    mass: float,
    velocity: float,
) -> float:
    """
    Translational kinetic energy:

        K = 1/2 mv²
    """

    if mass < 0:
        raise ValueError(
            "Mass cannot be negative."
        )

    return (
        0.5
        * mass
        * velocity**2
    )


def collision_kinetic_energy_loss(
    mass_1: float,
    velocity_1_initial: float,
    mass_2: float,
    velocity_2_initial: float,
    velocity_1_final: float,
    velocity_2_final: float,
) -> float:
    """
    Kinetic-energy loss during a collision:

        ΔK_loss = K_initial - K_final

    A positive value indicates that kinetic energy
    was converted to other forms.
    """

    initial_energy = (
        kinetic_energy(
            mass_1,
            velocity_1_initial,
        )
        + kinetic_energy(
            mass_2,
            velocity_2_initial,
        )
    )

    final_energy = (
        kinetic_energy(
            mass_1,
            velocity_1_final,
        )
        + kinetic_energy(
            mass_2,
            velocity_2_final,
        )
    )

    return (
        initial_energy
        - final_energy
    )
