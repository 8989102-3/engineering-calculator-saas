
"""
Electromagnetic induction and inductance foundation.

Phase 4 of the Engineering Calculator SaaS electromagnetism module.

Uses the shared mathematics engine wherever applicable.
"""

import math
from math import pi

from backend.math_engine import (
    add,
    subtract,
    multiply,
    divide,
    power,
    square,
    square_root,
    sine,
    cosine,
    dot_product,
    cross_product,
    vector_magnitude,
    scalar_vector,
)

# ---------------------------------------------------------------------------
# Physical constants
# ---------------------------------------------------------------------------

MU_0 = 4.0 * pi * 1e-7


# ===========================================================================
# FARADAY / LENZ LAW
# ===========================================================================

def faraday_induced_emf(flux_rate):
    """
    Faraday's law for a single-turn loop.

    E = -dPhi_B/dt
    """
    return -flux_rate


def faraday_induced_emf_n_turns(turns, flux_rate):
    """
    Faraday's law for an N-turn coil.

    E = -N dPhi_B/dt
    """
    return -turns * flux_rate


def induced_emf_from_flux_change(
    flux_initial,
    flux_final,
    time_initial,
    time_final,
):
    """
    Average induced EMF from a finite magnetic-flux change.

    E = -(Phi_final - Phi_initial) / (t_final - t_initial)
    """
    delta_flux = flux_final - flux_initial
    delta_time = time_final - time_initial

    if delta_time == 0:
        raise ValueError("time interval must be non-zero")

    return -delta_flux / delta_time


# ===========================================================================
# MOTIONAL EMF
# ===========================================================================

def motional_emf(magnetic_field, length, velocity):
    """
    Magnitude of motional EMF for mutually perpendicular B, l and v.

    E = B l v
    """
    return magnetic_field * length * velocity


def motional_emf_angle(
    magnetic_field,
    length,
    velocity,
    angle,
):
    """
    Motional EMF magnitude including the angle between v and B.

    E = B l v sin(theta)
    """
    return magnetic_field * length * velocity * sine(angle)


def motional_emf_vector(velocity_vector, magnetic_field_vector, length_vector):
    """
    Vector-based motional EMF contribution.

    Magnitude form:
        |E| = |(v x B) · l_hat| * |l|

    This function returns the scalar projection of v x B
    along the supplied length vector.
    """
    vxB = cross_product(velocity_vector, magnetic_field_vector)
    length_magnitude = vector_magnitude(length_vector)

    if length_magnitude == 0:
        raise ValueError("length vector must be non-zero")

    length_hat = scalar_vector(
        divide(1.0, length_magnitude),
        length_vector,
    )

    return dot_product(vxB, length_hat) * length_magnitude


# ===========================================================================
# FLUX LINKAGE
# ===========================================================================

def flux_linkage(turns, magnetic_flux):
    """
    Magnetic flux linkage.

    lambda = N Phi
    """
    return turns * magnetic_flux


# ===========================================================================
# INDUCTANCE
# ===========================================================================

def self_inductance(flux_linkage_value, current):
    """
    Self-inductance from flux linkage.

    L = lambda / I
    """
    if current == 0:
        raise ValueError("current must be non-zero")

    return flux_linkage_value / current


def inductive_emf(inductance, current_rate):
    """
    Inductor voltage magnitude/sign convention.

    V = -L dI/dt
    """
    return -inductance * current_rate


def inductive_voltage(inductance, current_rate):
    """
    Magnitude of voltage across an inductor.

    V = L dI/dt
    """
    return inductance * current_rate


# ===========================================================================
# MAGNETIC ENERGY
# ===========================================================================

def magnetic_energy_inductor(inductance, current):
    """
    Energy stored in an inductor.

    U = 1/2 L I^2
    """
    return 0.5 * inductance * current * current


# ===========================================================================
# SOLENOID INDUCTANCE
# ===========================================================================

def solenoid_inductance(
    permeability,
    turns,
    area,
    length,
):
    """
    Ideal long-solenoid inductance.

    L = mu N^2 A / l
    """
    if length == 0:
        raise ValueError("solenoid length must be non-zero")

    return permeability * turns * turns * area / length


def air_core_solenoid_inductance(
    turns,
    area,
    length,
):
    """
    Ideal air-core solenoid inductance.

    Uses mu_0.
    """
    return solenoid_inductance(
        MU_0,
        turns,
        area,
        length,
    )


# ===========================================================================
# TOROID INDUCTANCE
# ===========================================================================

def toroid_inductance(
    permeability,
    turns,
    area,
    mean_radius,
):
    """
    Ideal toroidal inductance.

    L = mu N^2 A / (2 pi r)
    """
    if mean_radius == 0:
        raise ValueError("mean radius must be non-zero")

    return (
        permeability
        * turns
        * turns
        * area
        / (2.0 * pi * mean_radius)
    )


def air_core_toroid_inductance(
    turns,
    area,
    mean_radius,
):
    """
    Ideal air-core toroidal inductance.
    """
    return toroid_inductance(
        MU_0,
        turns,
        area,
        mean_radius,
    )


# ===========================================================================
# RL CIRCUIT
# ===========================================================================

def rl_time_constant(inductance, resistance):
    """
    RL time constant.

    tau = L / R
    """
    if resistance == 0:
        raise ValueError("resistance must be non-zero")

    return inductance / resistance


def rl_current_growth(
    voltage,
    resistance,
    inductance,
    time,
):
    """
    Current growth in a series RL circuit after a DC voltage step.

    I(t) = V/R * (1 - exp(-t/tau))
    """
    if resistance == 0:
        raise ValueError("resistance must be non-zero")
    if inductance == 0:
        raise ValueError("inductance must be non-zero")

    tau = inductance / resistance
    return (
        voltage / resistance
        * (1.0 - math.exp(-time / tau))
    )


def rl_current_decay(
    initial_current,
    resistance,
    inductance,
    time,
):
    """
    Current decay in an RL circuit.

    I(t) = I0 exp(-t/tau)
    """
    if resistance == 0:
        raise ValueError("resistance must be non-zero")
    if inductance == 0:
        raise ValueError("inductance must be non-zero")

    tau = inductance / resistance
    return initial_current * math.exp(-time / tau)


def rl_voltage_growth(
    voltage,
    resistance,
    inductance,
    time,
):
    """
    Resistor voltage during RL current growth.
    """
    current = rl_current_growth(
        voltage,
        resistance,
        inductance,
        time,
    )
    return resistance * current


def rl_inductor_voltage_growth(
    voltage,
    resistance,
    inductance,
    time,
):
    """
    Inductor voltage during RL current growth.

    V_L(t) = V exp(-t/tau)
    """
    if resistance == 0:
        raise ValueError("resistance must be non-zero")
    if inductance == 0:
        raise ValueError("inductance must be non-zero")

    tau = inductance / resistance
    return voltage * math.exp(-time / tau)


# ===========================================================================
# ENERGY / FLUX RELATIONS
# ===========================================================================

def magnetic_flux_from_inductance(inductance, current):
    """
    Magnetic flux from L = Phi/I for a single effective flux linkage.
    """
    return inductance * current


def current_from_magnetic_energy(inductance, energy):
    """
    Current corresponding to stored magnetic energy.

    I = sqrt(2U/L)
    """
    if inductance <= 0:
        raise ValueError("inductance must be positive")
    if energy < 0:
        raise ValueError("energy must be non-negative")

    return square_root(
        divide(
            2.0 * energy,
            inductance,
        )
    )


# ===========================================================================
# MOTIONAL EMF — PERPENDICULAR CASE
# ===========================================================================

def motional_emf_perpendicular(
    magnetic_field,
    length,
    velocity,
):
    """
    Motional EMF for motion perpendicular to a magnetic field.

    E = B L v

    Parameters
    ----------
    magnetic_field : float
        Magnetic flux density B in tesla.
    length : float
        Conductor length in meters.
    velocity : float
        Conductor velocity in m/s.

    Returns
    -------
    float
        Motional EMF in volts.
    """
    return (
        magnetic_field
        * length
        * velocity
    )


# ===========================================================================
# MAGNETIC ENERGY STORED IN AN INDUCTOR
# ===========================================================================

def inductor_energy(
    inductance,
    current,
):
    """
    Magnetic energy stored in an inductor.

    U = 1/2 L I^2

    Parameters
    ----------
    inductance : float
        Inductance L in henries.
    current : float
        Current I in amperes.

    Returns
    -------
    float
        Stored magnetic energy in joules.
    """
    return (
        0.5
        * inductance
        * current
        * current
    )


# ===========================================================================
# INDUCTOR VOLTAGE
# ===========================================================================

def inductor_voltage(
    inductance,
    current_rate,
):
    """
    Voltage across an ideal inductor.

    V = L dI/dt

    Parameters
    ----------
    inductance : float
        Inductance L in henries.
    current_rate : float
        Current derivative dI/dt in A/s.

    Returns
    -------
    float
        Inductor voltage in volts.
    """
    return (
        inductance
        * current_rate
    )


# ===========================================================================
# RL CIRCUIT VOLTAGE
# ===========================================================================

def rl_voltage(
    voltage,
    resistance,
    inductance,
    time,
):
    """
    Resistor voltage during current growth in a series RL circuit.

    I(t) = V/R * (1 - exp(-t/tau))

    Therefore:

    V_R(t) = V * (1 - exp(-t/tau))

    where:

    tau = L/R

    Parameters
    ----------
    voltage : float
        Applied DC voltage.
    resistance : float
        Resistance in ohms.
    inductance : float
        Inductance in henries.
    time : float
        Time after switching in seconds.

    Returns
    -------
    float
        Resistor voltage in volts.
    """
    if resistance == 0:
        raise ValueError("resistance must be non-zero")

    if inductance == 0:
        raise ValueError("inductance must be non-zero")

    tau = inductance / resistance

    return (
        voltage
        * (1.0 - math.exp(-time / tau))
    )


# ===========================================================================
# SERIES INDUCTORS
# ===========================================================================

def series_inductance(
    inductances,
):
    """
    Equivalent inductance of uncoupled inductors connected in series.

    L_eq = L1 + L2 + ... + Ln

    Parameters
    ----------
    inductances : iterable of float
        Individual inductances in henries.

    Returns
    -------
    float
        Equivalent inductance in henries.
    """
    inductances = list(inductances)

    if not inductances:
        raise ValueError(
            "inductances must contain at least one value"
        )

    return sum(inductances)


# ===========================================================================
# PARALLEL INDUCTORS
# ===========================================================================

def parallel_inductance(
    inductances,
):
    """
    Equivalent inductance of uncoupled inductors connected in parallel.

    1/L_eq = 1/L1 + 1/L2 + ... + 1/Ln

    Parameters
    ----------
    inductances : iterable of float
        Individual inductances in henries.

    Returns
    -------
    float
        Equivalent inductance in henries.
    """
    inductances = list(inductances)

    if not inductances:
        raise ValueError(
            "inductances must contain at least one value"
        )

    if any(L == 0 for L in inductances):
        raise ValueError(
            "inductances must be non-zero"
        )

    reciprocal_sum = sum(
        1.0 / L
        for L in inductances
    )

    return 1.0 / reciprocal_sum

