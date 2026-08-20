
import math

from backend.calculators.thermodynamics.cycles import (
    OttoCycleCalculator,
    DieselCycleCalculator,
    BraytonCycleCalculator,
)


# ============================================================
# OTTO CYCLE
# ============================================================

def test_otto_cycle():

    calculator = (
        OttoCycleCalculator()
    )


    result = calculator.calculate(

        compression_ratio=8.0,

        gamma=1.4,

        temperature_initial=300.0,

        pressure_initial=100000.0,

    )


    expected_efficiency = (

        1
        -
        1
        /
        (
            8.0 ** 0.4
        )

    )


    assert abs(

        result["thermal_efficiency"]
        - expected_efficiency

    ) < 1e-12


    assert (
        result["heat_added"]
        > 0
    )


    assert (
        result["heat_rejected"]
        > 0
    )


    assert (
        result["net_work"]
        > 0
    )


# ============================================================
# OTTO COMPRESSION STATE
# ============================================================

def test_otto_compression_state():

    calculator = (
        OttoCycleCalculator()
    )


    result = calculator.calculate(

        compression_ratio=10.0,

        gamma=1.4,

        temperature_initial=300.0,

        pressure_initial=100000.0,

    )


    expected_temperature = (

        300.0
        * 10.0 ** 0.4

    )


    expected_pressure = (

        100000.0
        * 10.0 ** 1.4

    )


    assert abs(

        result["temperature_2"]
        - expected_temperature

    ) < 1e-12


    assert abs(

        result["pressure_2"]
        - expected_pressure

    ) < 1e-6


# ============================================================
# DIESEL CYCLE
# ============================================================

def test_diesel_cycle():

    calculator = (
        DieselCycleCalculator()
    )


    result = calculator.calculate(

        compression_ratio=18.0,

        cutoff_ratio=2.0,

        gamma=1.4,

        temperature_initial=300.0,

        pressure_initial=100000.0,

    )


    assert (
        result["heat_added"]
        > 0
    )


    assert (
        result["heat_rejected"]
        > 0
    )


    assert (
        result["net_work"]
        > 0
    )


    assert (
        0
        <
        result["thermal_efficiency"]
        <
        1
    )


# ============================================================
# DIESEL CONSTANT-PRESSURE HEAT ADDITION
# ============================================================

def test_diesel_constant_pressure():

    calculator = (
        DieselCycleCalculator()
    )


    result = calculator.calculate(

        compression_ratio=18.0,

        cutoff_ratio=1.5,

        gamma=1.4,

        temperature_initial=300.0,

        pressure_initial=100000.0,

    )


    assert abs(

        result["pressure_3"]
        -
        result["pressure_2"]

    ) < 1e-12


# ============================================================
# BRAYTON CYCLE
# ============================================================

def test_brayton_cycle():

    calculator = (
        BraytonCycleCalculator()
    )


    result = calculator.calculate(

        pressure_ratio=10.0,

        gamma=1.4,

        temperature_initial=300.0,

        pressure_initial=100000.0,

        temperature_max=1400.0,

    )


    expected_efficiency = (

        1
        -
        1
        /
        (
            10.0
            **
            (
                0.4 / 1.4
            )
        )

    )


    assert abs(

        result["thermal_efficiency"]
        - expected_efficiency

    ) < 1e-12


    assert (
        result["net_work"]
        > 0
    )


# ============================================================
# BRAYTON PRESSURE STATES
# ============================================================

def test_brayton_pressure_states():

    calculator = (
        BraytonCycleCalculator()
    )


    result = calculator.calculate(

        pressure_ratio=8.0,

        gamma=1.4,

        temperature_initial=300.0,

        pressure_initial=100000.0,

        temperature_max=1200.0,

    )


    assert abs(

        result["pressure_2"]
        - 800000.0

    ) < 1e-12


    assert abs(

        result["pressure_3"]
        - result["pressure_2"]

    ) < 1e-12


    assert abs(

        result["pressure_4"]
        - result["pressure_1"]

    ) < 1e-12


# ============================================================
# BRAYTON TEMPERATURE RELATION
# ============================================================

def test_brayton_temperature_relation():

    calculator = (
        BraytonCycleCalculator()
    )


    result = calculator.calculate(

        pressure_ratio=10.0,

        gamma=1.4,

        temperature_initial=300.0,

        pressure_initial=100000.0,

        temperature_max=1400.0,

    )


    expected_T2 = (

        300.0
        *
        10.0
        **
        (
            0.4 / 1.4
        )

    )


    assert abs(

        result["temperature_2"]
        - expected_T2

    ) < 1e-12


# ============================================================
# OTTO UNIT-AWARE INPUT
#
# Floating-point conversion may produce:
#
#     26.850000000000023
#
# instead of:
#
#     26.85
#
# Therefore use numerical tolerance.
# ============================================================

def test_otto_units():

    calculator = (
        OttoCycleCalculator()
    )


    result = calculator.calculate(

        compression_ratio=8.0,

        gamma=1.4,

        temperature_initial=26.85,

        pressure_initial=1.0,

        temperature_unit="C",

        pressure_unit="bar",

        temperature_output_unit="C",

        pressure_output_unit="kPa",

    )


    assert abs(

        result["pressure_1"]
        - 100.0

    ) < 1e-12


    assert abs(

        result["temperature_1"]
        - 26.85

    ) < 1e-12


# ============================================================
# INVALID OTTO RATIO
# ============================================================

def test_invalid_otto_ratio():

    calculator = (
        OttoCycleCalculator()
    )


    try:

        calculator.calculate(

            compression_ratio=1.0,

            gamma=1.4,

            temperature_initial=300,

            pressure_initial=100000,

        )

    except ValueError:

        return


    raise AssertionError(
        "Compression ratio <= 1 should fail."
    )


# ============================================================
# INVALID DIESEL CUTOFF
# ============================================================

def test_invalid_diesel_cutoff():

    calculator = (
        DieselCycleCalculator()
    )


    try:

        calculator.calculate(

            compression_ratio=18,

            cutoff_ratio=1,

            gamma=1.4,

            temperature_initial=300,

            pressure_initial=100000,

        )

    except ValueError:

        return


    raise AssertionError(
        "Cutoff ratio <= 1 should fail."
    )


# ============================================================
# INVALID BRAYTON PRESSURE RATIO
# ============================================================

def test_invalid_brayton_ratio():

    calculator = (
        BraytonCycleCalculator()
    )


    try:

        calculator.calculate(

            pressure_ratio=1,

            gamma=1.4,

            temperature_initial=300,

            pressure_initial=100000,

            temperature_max=1200,

        )

    except ValueError:

        return


    raise AssertionError(
        "Pressure ratio <= 1 should fail."
    )
