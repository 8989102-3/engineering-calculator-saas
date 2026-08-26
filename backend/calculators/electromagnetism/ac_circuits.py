
"""
AC circuits and electromagnetic oscillations foundation.

Phase 5 of the Engineering Calculator SaaS electromagnetism module.

The module provides fundamental sinusoidal AC, impedance, reactance,
RLC resonance, power-factor, and LC/RLC oscillation calculations.

Shared mathematics are imported from backend.math_engine wherever applicable.
"""

import math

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
)


# =============================================================================
# AC WAVEFORM FUNDAMENTALS
# =============================================================================

def angular_frequency(frequency):
    """Angular frequency: omega = 2*pi*f."""
    if frequency < 0:
        raise ValueError("frequency must be non-negative")
    return 2.0 * math.pi * frequency


def frequency_from_angular_frequency(omega):
    """Frequency from angular frequency: f = omega/(2*pi)."""
    return omega / (2.0 * math.pi)


def period_from_frequency(frequency):
    """Period: T = 1/f."""
    if frequency <= 0:
        raise ValueError("frequency must be positive")
    return 1.0 / frequency


def frequency_from_period(period):
    """Frequency: f = 1/T."""
    if period <= 0:
        raise ValueError("period must be positive")
    return 1.0 / period


def ac_instantaneous_voltage(
    peak_voltage,
    frequency,
    time,
    phase=0.0,
):
    """
    Instantaneous sinusoidal voltage.

    v(t) = V_peak * sin(omega*t + phase)
    """
    omega = angular_frequency(frequency)
    return peak_voltage * math.sin(omega * time + phase)


def ac_instantaneous_current(
    peak_current,
    frequency,
    time,
    phase=0.0,
):
    """
    Instantaneous sinusoidal current.

    i(t) = I_peak * sin(omega*t + phase)
    """
    omega = angular_frequency(frequency)
    return peak_current * math.sin(omega * time + phase)


# =============================================================================
# RMS / PEAK RELATIONSHIPS
# =============================================================================

def rms_from_peak(peak_value):
    """RMS value of a sinusoidal quantity."""
    return peak_value / math.sqrt(2.0)


def peak_from_rms(rms_value):
    """Peak value of a sinusoidal quantity."""
    return rms_value * math.sqrt(2.0)


# =============================================================================
# PHASE
# =============================================================================

def phase_difference(phase_voltage, phase_current):
    """Phase difference: phi = phi_V - phi_I."""
    return phase_voltage - phase_current


# =============================================================================
# REACTANCE
# =============================================================================

def inductive_reactance(inductance, frequency):
    """
    Inductive reactance.

    X_L = omega*L
    """
    if inductance < 0:
        raise ValueError("inductance must be non-negative")
    return angular_frequency(frequency) * inductance


def capacitive_reactance(capacitance, frequency):
    """
    Capacitive reactance magnitude.

    X_C = 1/(omega*C)
    """
    if capacitance <= 0:
        raise ValueError("capacitance must be positive")
    if frequency <= 0:
        raise ValueError("frequency must be positive")

    return 1.0 / (
        angular_frequency(frequency) * capacitance
    )


# =============================================================================
# IMPEDANCE
# =============================================================================

def series_rlc_impedance(
    resistance,
    inductance,
    capacitance,
    frequency,
):
    """
    Magnitude of series RLC impedance.

    |Z| = sqrt(R^2 + (X_L - X_C)^2)
    """
    if resistance < 0:
        raise ValueError("resistance must be non-negative")

    xl = inductive_reactance(inductance, frequency)
    xc = capacitive_reactance(capacitance, frequency)

    return math.sqrt(
        resistance ** 2
        + (xl - xc) ** 2
    )


def series_rlc_impedance_complex(
    resistance,
    inductance,
    capacitance,
    frequency,
):
    """
    Complex series RLC impedance.

    Z = R + j(X_L - X_C)
    """
    if resistance < 0:
        raise ValueError("resistance must be non-negative")

    xl = inductive_reactance(inductance, frequency)
    xc = capacitive_reactance(capacitance, frequency)

    return complex(
        resistance,
        xl - xc,
    )


def impedance_phase_angle(
    resistance,
    inductance,
    capacitance,
    frequency,
):
    """
    Series RLC impedance phase angle.

    phi = atan2(X_L - X_C, R)
    """
    if resistance == 0:
        reactive = (
            inductive_reactance(inductance, frequency)
            - capacitive_reactance(capacitance, frequency)
        )

        if reactive > 0:
            return math.pi / 2.0

        if reactive < 0:
            return -math.pi / 2.0

        return 0.0

    xl = inductive_reactance(inductance, frequency)
    xc = capacitive_reactance(capacitance, frequency)

    return math.atan2(
        xl - xc,
        resistance,
    )


# =============================================================================
# AC CURRENT / VOLTAGE
# =============================================================================

def ac_current_from_rms_voltage(
    rms_voltage,
    impedance,
):
    """I_RMS = V_RMS / |Z|."""
    if impedance == 0:
        raise ValueError("impedance must be non-zero")

    return rms_voltage / impedance


def ac_voltage_from_rms_current(
    rms_current,
    impedance,
):
    """V_RMS = I_RMS*|Z|."""
    return rms_current * impedance


def rlc_current(
    rms_voltage,
    resistance,
    inductance,
    capacitance,
    frequency,
):
    """RMS current through a series RLC circuit."""
    impedance = series_rlc_impedance(
        resistance,
        inductance,
        capacitance,
        frequency,
    )

    return ac_current_from_rms_voltage(
        rms_voltage,
        impedance,
    )


# =============================================================================
# RESONANCE
# =============================================================================

def rlc_resonant_frequency(
    inductance,
    capacitance,
):
    """
    Series/parallel ideal RLC resonance frequency.

    f0 = 1/(2*pi*sqrt(L*C))
    """
    if inductance <= 0:
        raise ValueError("inductance must be positive")

    if capacitance <= 0:
        raise ValueError("capacitance must be positive")

    return 1.0 / (
        2.0
        * math.pi
        * math.sqrt(inductance * capacitance)
    )


def rlc_resonant_angular_frequency(
    inductance,
    capacitance,
):
    """Resonant angular frequency: omega_0 = 1/sqrt(LC)."""
    if inductance <= 0:
        raise ValueError("inductance must be positive")

    if capacitance <= 0:
        raise ValueError("capacitance must be positive")

    return 1.0 / math.sqrt(
        inductance * capacitance
    )


def resonance_condition(
    inductance,
    capacitance,
    frequency,
):
    """
    Return the reactive balance X_L - X_C.

    At ideal resonance this is zero.
    """
    return (
        inductive_reactance(inductance, frequency)
        - capacitive_reactance(capacitance, frequency)
    )


# =============================================================================
# POWER
# =============================================================================

def power_factor_from_phase(phase_angle):
    """Power factor = cos(phi)."""
    return math.cos(phase_angle)


def power_factor_rlc(
    resistance,
    inductance,
    capacitance,
    frequency,
):
    """Power factor of a series RLC circuit."""
    phase = impedance_phase_angle(
        resistance,
        inductance,
        capacitance,
        frequency,
    )

    return power_factor_from_phase(phase)


def real_power(
    rms_voltage,
    rms_current,
    power_factor,
):
    """Real/average AC power: P = VI cos(phi)."""
    return rms_voltage * rms_current * power_factor


def apparent_power(
    rms_voltage,
    rms_current,
):
    """Apparent power: S = VI."""
    return rms_voltage * rms_current


def reactive_power(
    rms_voltage,
    rms_current,
    power_factor,
):
    """
    Reactive power magnitude.

    Q = VI*sin(phi)
    """
    if abs(power_factor) > 1.0:
        raise ValueError("power factor must be between -1 and 1")

    phase_sine = math.sqrt(
        max(
            0.0,
            1.0 - power_factor ** 2,
        )
    )

    return rms_voltage * rms_current * phase_sine


# =============================================================================
# ELEMENT POWER
# =============================================================================

def resistor_ac_power(
    rms_current,
    resistance,
):
    """Average resistor power: P = I_RMS^2 R."""
    return rms_current ** 2 * resistance


def inductor_reactive_power(
    rms_current,
    inductance,
    frequency,
):
    """Ideal inductor reactive power: Q_L = I_RMS^2 X_L."""
    return (
        rms_current ** 2
        * inductive_reactance(inductance, frequency)
    )


def capacitor_reactive_power(
    rms_current,
    capacitance,
    frequency,
):
    """Ideal capacitor reactive power magnitude: Q_C = I_RMS^2 X_C."""
    return (
        rms_current ** 2
        * capacitive_reactance(capacitance, frequency)
    )


# =============================================================================
# LC OSCILLATION
# =============================================================================

def lc_oscillation_angular_frequency(
    inductance,
    capacitance,
):
    """Ideal LC angular frequency."""
    return rlc_resonant_angular_frequency(
        inductance,
        capacitance,
    )


def lc_oscillation_frequency(
    inductance,
    capacitance,
):
    """Ideal LC oscillation frequency."""
    return rlc_resonant_frequency(
        inductance,
        capacitance,
    )


def lc_oscillation_period(
    inductance,
    capacitance,
):
    """Ideal LC oscillation period."""
    omega = lc_oscillation_angular_frequency(
        inductance,
        capacitance,
    )

    return 2.0 * math.pi / omega


# =============================================================================
# RLC QUALITY FACTOR / DAMPING
# =============================================================================

def series_rlc_quality_factor(
    resistance,
    inductance,
    capacitance,
):
    """
    Series RLC quality factor at resonance.

    Q = omega_0 L / R
    """
    if resistance <= 0:
        raise ValueError("resistance must be positive")

    omega_0 = rlc_resonant_angular_frequency(
        inductance,
        capacitance,
    )

    return omega_0 * inductance / resistance


def series_rlc_bandwidth(
    resistance,
    inductance,
):
    """
    Angular-frequency bandwidth in rad/s.

    Delta omega = R/L
    """
    if resistance < 0:
        raise ValueError("resistance must be non-negative")

    if inductance <= 0:
        raise ValueError("inductance must be positive")

    return resistance / inductance


def rlc_damping_coefficient(
    resistance,
    inductance,
):
    """
    Series RLC damping coefficient.

    alpha = R/(2L)
    """
    if inductance <= 0:
        raise ValueError("inductance must be positive")

    return resistance / (
        2.0 * inductance
    )
