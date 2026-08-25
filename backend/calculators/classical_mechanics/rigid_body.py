"""
Classical Mechanics — Rigid-Body & Rolling Mechanics

Moment-of-inertia and rolling-motion relations.

SI units are used throughout.

Mass:
    kg

Length / radius:
    m

Moment of inertia:
    kg·m²

Velocity:
    m/s

Acceleration:
    m/s²

Angular velocity:
    rad/s

Incline angle:
    degrees
"""

import math


def thin_rod_moment_of_inertia_center(
    mass: float,
    length: float,
) -> float:
    """
    Thin rod rotating about an axis through its
    center and perpendicular to the rod:

        I = (1/12)mL²
    """

    if mass < 0:
        raise ValueError(
            "Mass cannot be negative."
        )

    if length < 0:
        raise ValueError(
            "Length cannot be negative."
        )

    return (
        mass
        * length**2
        / 12
    )


def thin_rod_moment_of_inertia_end(
    mass: float,
    length: float,
) -> float:
    """
    Thin rod rotating about an axis through one
    end and perpendicular to the rod:

        I = (1/3)mL²
    """

    if mass < 0:
        raise ValueError(
            "Mass cannot be negative."
        )

    if length < 0:
        raise ValueError(
            "Length cannot be negative."
        )

    return (
        mass
        * length**2
        / 3
    )


def solid_disk_moment_of_inertia(
    mass: float,
    radius: float,
) -> float:
    """
    Solid disk or solid cylinder about its central
    symmetry axis:

        I = (1/2)mR²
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
        0.5
        * mass
        * radius**2
    )


def hoop_moment_of_inertia(
    mass: float,
    radius: float,
) -> float:
    """
    Thin hoop about its central symmetry axis:

        I = mR²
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


def solid_sphere_moment_of_inertia(
    mass: float,
    radius: float,
) -> float:
    """
    Solid sphere about a diameter:

        I = (2/5)mR²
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
        2
        * mass
        * radius**2
        / 5
    )


def spherical_shell_moment_of_inertia(
    mass: float,
    radius: float,
) -> float:
    """
    Thin spherical shell about a diameter:

        I = (2/3)mR²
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
        2
        * mass
        * radius**2
        / 3
    )


def parallel_axis_moment_of_inertia(
    moment_of_inertia_center: float,
    mass: float,
    distance: float,
) -> float:
    """
    Parallel-axis theorem:

        I = I_cm + md²
    """

    if moment_of_inertia_center < 0:
        raise ValueError(
            "Reference moment of inertia cannot "
            "be negative."
        )

    if mass < 0:
        raise ValueError(
            "Mass cannot be negative."
        )

    if distance < 0:
        raise ValueError(
            "Distance cannot be negative."
        )

    return (
        moment_of_inertia_center
        + mass * distance**2
    )


def rolling_angular_velocity(
    velocity: float,
    radius: float,
) -> float:
    """
    Rolling without slipping:

        v = Rω

    Therefore:

        ω = v/R
    """

    if radius <= 0:
        raise ValueError(
            "Radius must be greater than zero."
        )

    return velocity / radius


def rolling_velocity(
    angular_velocity: float,
    radius: float,
) -> float:
    """
    Rolling without slipping:

        v = Rω
    """

    if radius < 0:
        raise ValueError(
            "Radius cannot be negative."
        )

    return (
        angular_velocity
        * radius
    )


def rolling_kinetic_energy(
    moment_of_inertia: float,
    angular_velocity: float,
) -> float:
    """
    Rotational kinetic energy of a rolling body:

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


def rolling_total_kinetic_energy(
    mass: float,
    velocity: float,
    moment_of_inertia: float,
    angular_velocity: float,
) -> float:
    """
    Total kinetic energy of a rolling rigid body:

        KE_total =
        1/2 mv² + 1/2 Iω²
    """

    if mass < 0:
        raise ValueError(
            "Mass cannot be negative."
        )

    translational = (
        0.5
        * mass
        * velocity**2
    )

    rotational = rolling_kinetic_energy(
        moment_of_inertia,
        angular_velocity,
    )

    return translational + rotational


def rolling_acceleration_incline(
    gravity: float,
    incline_angle: float,
    moment_of_inertia: float,
    mass: float,
    radius: float,
) -> float:
    """
    Acceleration of a rigid body rolling without
    slipping down an incline:

        a =
        g sin(θ)
        ----------------
        1 + I/(mR²)

    incline_angle is measured in degrees.
    """

    if gravity < 0:
        raise ValueError(
            "Gravity cannot be negative."
        )

    if moment_of_inertia < 0:
        raise ValueError(
            "Moment of inertia cannot be negative."
        )

    if mass <= 0:
        raise ValueError(
            "Mass must be greater than zero."
        )

    if radius <= 0:
        raise ValueError(
            "Radius must be greater than zero."
        )

    theta = math.radians(
        incline_angle
    )

    denominator = (
        1
        + moment_of_inertia
        / (mass * radius**2)
    )

    return (
        gravity
        * math.sin(theta)
        / denominator
    )


def rolling_distance_from_height(
    height: float,
    gravity: float,
    moment_of_inertia: float,
    mass: float,
    radius: float,
) -> float:
    """
    Velocity is obtained from conservation of
    mechanical energy for rolling from a vertical
    height h:

        mgh =
        1/2 mv² + 1/2 I(v/R)²

    Therefore:

        v² =
        2gh /
        [1 + I/(mR²)]

    Returns the resulting rolling speed.
    """

    if height < 0:
        raise ValueError(
            "Height cannot be negative."
        )

    if gravity < 0:
        raise ValueError(
            "Gravity cannot be negative."
        )

    if moment_of_inertia < 0:
        raise ValueError(
            "Moment of inertia cannot be negative."
        )

    if mass <= 0:
        raise ValueError(
            "Mass must be greater than zero."
        )

    if radius <= 0:
        raise ValueError(
            "Radius must be greater than zero."
        )

    denominator = (
        1
        + moment_of_inertia
        / (mass * radius**2)
    )

    return math.sqrt(
        2
        * gravity
        * height
        / denominator
    )
