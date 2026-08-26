
"""
Phase 5 AC-circuit calculator specifications.

The specifications map public calculator IDs to the corresponding
electromagnetism foundation functions.
"""

from backend.calculators.electromagnetism.ac_circuits import (
    angular_frequency,
    frequency_from_angular_frequency,
    period_from_frequency,
    frequency_from_period,
    ac_instantaneous_voltage,
    ac_instantaneous_current,
    rms_from_peak,
    peak_from_rms,
    phase_difference,
    inductive_reactance,
    capacitive_reactance,
    series_rlc_impedance,
    series_rlc_impedance_complex,
    impedance_phase_angle,
    ac_current_from_rms_voltage,
    ac_voltage_from_rms_current,
    rlc_current,
    rlc_resonant_frequency,
    rlc_resonant_angular_frequency,
    resonance_condition,
    power_factor_from_phase,
    power_factor_rlc,
    real_power,
    apparent_power,
    reactive_power,
    resistor_ac_power,
    inductor_reactive_power,
    capacitor_reactive_power,
    lc_oscillation_angular_frequency,
    lc_oscillation_frequency,
    lc_oscillation_period,
    series_rlc_quality_factor,
    series_rlc_bandwidth,
    rlc_damping_coefficient,
)


CALCULATORS = {
    "electromagnetism-angular-frequency": {
        "function": angular_frequency,
        "inputs": ["frequency"],
    },
    "electromagnetism-frequency-from-angular-frequency": {
        "function": frequency_from_angular_frequency,
        "inputs": ["omega"],
    },
    "electromagnetism-period-from-frequency": {
        "function": period_from_frequency,
        "inputs": ["frequency"],
    },
    "electromagnetism-frequency-from-period": {
        "function": frequency_from_period,
        "inputs": ["period"],
    },
    "electromagnetism-ac-instantaneous-voltage": {
        "function": ac_instantaneous_voltage,
        "inputs": [
            "peak_voltage",
            "frequency",
            "time",
            "phase",
        ],
    },
    "electromagnetism-ac-instantaneous-current": {
        "function": ac_instantaneous_current,
        "inputs": [
            "peak_current",
            "frequency",
            "time",
            "phase",
        ],
    },
    "electromagnetism-rms-from-peak": {
        "function": rms_from_peak,
        "inputs": ["peak_value"],
    },
    "electromagnetism-peak-from-rms": {
        "function": peak_from_rms,
        "inputs": ["rms_value"],
    },
    "electromagnetism-phase-difference": {
        "function": phase_difference,
        "inputs": [
            "phase_voltage",
            "phase_current",
        ],
    },
    "electromagnetism-inductive-reactance": {
        "function": inductive_reactance,
        "inputs": [
            "inductance",
            "frequency",
        ],
    },
    "electromagnetism-capacitive-reactance": {
        "function": capacitive_reactance,
        "inputs": [
            "capacitance",
            "frequency",
        ],
    },
    "electromagnetism-series-rlc-impedance": {
        "function": series_rlc_impedance,
        "inputs": [
            "resistance",
            "inductance",
            "capacitance",
            "frequency",
        ],
    },
    "electromagnetism-series-rlc-impedance-complex": {
        "function": series_rlc_impedance_complex,
        "inputs": [
            "resistance",
            "inductance",
            "capacitance",
            "frequency",
        ],
    },
    "electromagnetism-impedance-phase-angle": {
        "function": impedance_phase_angle,
        "inputs": [
            "resistance",
            "inductance",
            "capacitance",
            "frequency",
        ],
    },
    "electromagnetism-ac-current-from-rms-voltage": {
        "function": ac_current_from_rms_voltage,
        "inputs": [
            "rms_voltage",
            "impedance",
        ],
    },
    "electromagnetism-ac-voltage-from-rms-current": {
        "function": ac_voltage_from_rms_current,
        "inputs": [
            "rms_current",
            "impedance",
        ],
    },
    "electromagnetism-rlc-current": {
        "function": rlc_current,
        "inputs": [
            "rms_voltage",
            "resistance",
            "inductance",
            "capacitance",
            "frequency",
        ],
    },
    "electromagnetism-rlc-resonant-frequency": {
        "function": rlc_resonant_frequency,
        "inputs": [
            "inductance",
            "capacitance",
        ],
    },
    "electromagnetism-rlc-resonant-angular-frequency": {
        "function": rlc_resonant_angular_frequency,
        "inputs": [
            "inductance",
            "capacitance",
        ],
    },
    "electromagnetism-rlc-resonance-condition": {
        "function": resonance_condition,
        "inputs": [
            "inductance",
            "capacitance",
            "frequency",
        ],
    },
    "electromagnetism-power-factor-from-phase": {
        "function": power_factor_from_phase,
        "inputs": ["phase_angle"],
    },
    "electromagnetism-rlc-power-factor": {
        "function": power_factor_rlc,
        "inputs": [
            "resistance",
            "inductance",
            "capacitance",
            "frequency",
        ],
    },
    "electromagnetism-real-power": {
        "function": real_power,
        "inputs": [
            "rms_voltage",
            "rms_current",
            "power_factor",
        ],
    },
    "electromagnetism-apparent-power": {
        "function": apparent_power,
        "inputs": [
            "rms_voltage",
            "rms_current",
        ],
    },
    "electromagnetism-reactive-power": {
        "function": reactive_power,
        "inputs": [
            "rms_voltage",
            "rms_current",
            "power_factor",
        ],
    },
    "electromagnetism-resistor-ac-power": {
        "function": resistor_ac_power,
        "inputs": [
            "rms_current",
            "resistance",
        ],
    },
    "electromagnetism-inductor-reactive-power": {
        "function": inductor_reactive_power,
        "inputs": [
            "rms_current",
            "inductance",
            "frequency",
        ],
    },
    "electromagnetism-capacitor-reactive-power": {
        "function": capacitor_reactive_power,
        "inputs": [
            "rms_current",
            "capacitance",
            "frequency",
        ],
    },
    "electromagnetism-lc-oscillation-angular-frequency": {
        "function": lc_oscillation_angular_frequency,
        "inputs": [
            "inductance",
            "capacitance",
        ],
    },
    "electromagnetism-lc-oscillation-frequency": {
        "function": lc_oscillation_frequency,
        "inputs": [
            "inductance",
            "capacitance",
        ],
    },
    "electromagnetism-lc-oscillation-period": {
        "function": lc_oscillation_period,
        "inputs": [
            "inductance",
            "capacitance",
        ],
    },
    "electromagnetism-series-rlc-quality-factor": {
        "function": series_rlc_quality_factor,
        "inputs": [
            "resistance",
            "inductance",
            "capacitance",
        ],
    },
    "electromagnetism-series-rlc-bandwidth": {
        "function": series_rlc_bandwidth,
        "inputs": [
            "resistance",
            "inductance",
        ],
    },
    "electromagnetism-rlc-damping-coefficient": {
        "function": rlc_damping_coefficient,
        "inputs": [
            "resistance",
            "inductance",
        ],
    },
}
