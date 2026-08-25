"""
Classical Mechanics — Oscillations & Simple Harmonic Motion

Mass-spring systems and simple harmonic motion.

SI units are used throughout.

Displacement:
    m

Velocity:
    m/s

Acceleration:
    m/s²

Mass:
    kg

Spring constant:
    N/m

Angular frequency:
    rad/s

Period:
    s

Frequency:
    Hz

Energy:
    J

Angles used by the SHM trigonometric functions
are expressed in radians.
"""

import math


def spring_restoring_force(
    spring_constant: float,
    displacement: float,
) -> float:
    """
    Hooke's law:

        F = -kx

    The negative sign indicates that the restoring
    force acts opposite to displacement.
    """

    if spring_constant < 0:
        raise ValueError(
            "Spring constant cannot be negative."
        )

    return (
        -spring_constant
        * displacement
    )


def spring_potential_energy(
    spring_constant: float,
    displacement: float,
) -> float:
    """
    Elastic potential energy:

        U = 1/2 kx²
    """

    if spring_constant < 0:
        raise ValueError(
            "Spring constant cannot be negative."
        )

    return (
        0.5
        * spring_constant
        * displacement**2
    )


def spring_angular_frequency(
    spring_constant: float,
    mass: float,
) -> float:
    """
    Angular frequency of a mass-spring oscillator:

        ω = sqrt(k/m)
    """

    if spring_constant < 0:
        raise ValueError(
            "Spring constant cannot be negative."
        )

    if mass <= 0:
        raise ValueError(
            "Mass must be greater than zero."
        )

    return math.sqrt(
        spring_constant / mass
    )


def spring_period(
    spring_constant: float,
    mass: float,
) -> float:
    """
    Period of a mass-spring oscillator:

        T = 2π sqrt(m/k)
    """

    if spring_constant <= 0:
        raise ValueError(
            "Spring constant must be greater than zero."
        )

    if mass <= 0:
        raise ValueError(
            "Mass must be greater than zero."
        )

    return (
        2
        * math.pi
        * math.sqrt(
            mass / spring_constant
        )
    )


def spring_frequency(
    spring_constant: float,
    mass: float,
) -> float:
    """
    Frequency of a mass-spring oscillator:

        f = (1 / 2π) sqrt(k/m)
    """

    return 1 / spring_period(
        spring_constant,
        mass,
    )


def pendulum_angular_frequency(
    length: float,
    gravity: float = 9.80665,
) -> float:
    """
    Small-angle simple pendulum angular frequency:

        ω = sqrt(g/L)
    """

    if length <= 0:
        raise ValueError(
            "Pendulum length must be greater than zero."
        )

    if gravity <= 0:
        raise ValueError(
            "Gravity must be greater than zero."
        )

    return math.sqrt(
        gravity / length
    )


def pendulum_period(
    length: float,
    gravity: float = 9.80665,
) -> float:
    """
    Small-angle simple pendulum period:

        T = 2π sqrt(L/g)
    """

    if length <= 0:
        raise ValueError(
            "Pendulum length must be greater than zero."
        )

    if gravity <= 0:
        raise ValueError(
            "Gravity must be greater than zero."
        )

    return (
        2
        * math.pi
        * math.sqrt(
            length / gravity
        )
    )


def pendulum_frequency(
    length: float,
    gravity: float = 9.80665,
) -> float:
    """
    Small-angle simple pendulum frequency:

        f = 1/T
    """

    return 1 / pendulum_period(
        length,
        gravity,
    )


def shm_displacement(
    amplitude: float,
    angular_frequency: float,
    time: float,
    phase: float = 0.0,
) -> float:
    """
    SHM displacement using:

        x(t) = A cos(ωt + φ)

    phase is in radians.
    """

    if amplitude < 0:
        raise ValueError(
            "Amplitude cannot be negative."
        )

    if angular_frequency < 0:
        raise ValueError(
            "Angular frequency cannot be negative."
        )

    return (
        amplitude
        * math.cos(
            angular_frequency * time
            + phase
        )
    )


def shm_velocity(
    amplitude: float,
    angular_frequency: float,
    time: float,
    phase: float = 0.0,
) -> float:
    """
    SHM velocity for:

        x(t) = A cos(ωt + φ)

        v(t) = -Aω sin(ωt + φ)
    """

    if amplitude < 0:
        raise ValueError(
            "Amplitude cannot be negative."
        )

    if angular_frequency < 0:
        raise ValueError(
            "Angular frequency cannot be negative."
        )

    return (
        -amplitude
        * angular_frequency
        * math.sin(
            angular_frequency * time
            + phase
        )
    )


def shm_acceleration(
    amplitude: float,
    angular_frequency: float,
    time: float,
    phase: float = 0.0,
) -> float:
    """
    SHM acceleration:

        a(t) = -Aω² cos(ωt + φ)

    Equivalently:

        a = -ω²x
    """

    if amplitude < 0:
        raise ValueError(
            "Amplitude cannot be negative."
        )

    if angular_frequency < 0:
        raise ValueError(
            "Angular frequency cannot be negative."
        )

    return (
        -amplitude
        * angular_frequency**2
        * math.cos(
            angular_frequency * time
            + phase
        )
    )


def shm_velocity_from_displacement(
    amplitude: float,
    angular_frequency: float,
    displacement: float,
) -> float:
    """
    SHM speed magnitude from displacement:

        v² = ω²(A² - x²)

    Returns the positive speed magnitude.
    """

    if amplitude < 0:
        raise ValueError(
            "Amplitude cannot be negative."
        )

    if angular_frequency < 0:
        raise ValueError(
            "Angular frequency cannot be negative."
        )

    if abs(displacement) > amplitude:
        raise ValueError(
            "Displacement cannot exceed amplitude."
        )

    value = (
        angular_frequency**2
        * (
            amplitude**2
            - displacement**2
        )
    )

    return math.sqrt(
        max(0.0, value)
    )


def shm_total_energy(
    mass: float,
    angular_frequency: float,
    amplitude: float,
) -> float:
    """
    Total mechanical energy of an SHM oscillator:

        E = 1/2 mω²A²
    """

    if mass < 0:
        raise ValueError(
            "Mass cannot be negative."
        )

    if angular_frequency < 0:
        raise ValueError(
            "Angular frequency cannot be negative."
        )

    if amplitude < 0:
        raise ValueError(
            "Amplitude cannot be negative."
        )

    return (
        0.5
        * mass
        * angular_frequency**2
        * amplitude**2
    )
