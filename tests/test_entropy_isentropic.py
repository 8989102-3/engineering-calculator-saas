
import math

from backend.calculators.thermodynamics.entropy import (
    SpecificEntropyChangeCalculator,
    IsentropicPressureTemperatureCalculator,
    IsentropicPressureVolumeCalculator,
    IsentropicTemperatureVolumeCalculator,
)


# ============================================================
# SPECIFIC ENTROPY CHANGE
# ============================================================

def test_specific_entropy_change():

    calculator = (
        SpecificEntropyChangeCalculator()
    )


    result = calculator.calculate(

        specific_heat_cp=1005,

        gas_constant=287,

        temperature_initial=300,

        temperature_final=600,

        pressure_initial=100000,

        pressure_final=100000,

    )


    expected = (

        1005
        * math.log(600 / 300)

    )


    assert abs(

        result[
            "specific_entropy_change_si"
        ]

        - expected

    ) < 1e-12


# ============================================================
# ISENTROPIC ENTROPY = 0
#
# IMPORTANT:
#
# cp, cv, R and gamma must be thermodynamically
# consistent:
#
#     cp - cv = R
#
#     gamma = cp / cv
#
# Therefore we derive gamma instead of hard-coding
# gamma = 1.4.
# ============================================================

def test_isentropic_entropy_zero():

    cp = 1005.0

    R = 287.0


    cv = (
        cp - R
    )


    gamma = (
        cp / cv
    )


    temperature_initial = 300.0

    temperature_final = 600.0

    pressure_initial = 100000.0


    pressure_final = (

        pressure_initial

        *

        (
            temperature_final
            /
            temperature_initial
        )

        ** (

            gamma
            /
            (gamma - 1.0)

        )

    )


    calculator = (
        SpecificEntropyChangeCalculator()
    )


    result = calculator.calculate(

        specific_heat_cp=cp,

        gas_constant=R,

        temperature_initial=temperature_initial,

        temperature_final=temperature_final,

        pressure_initial=pressure_initial,

        pressure_final=pressure_final,

    )


    assert abs(

        result[
            "specific_entropy_change_si"
        ]

    ) < 1e-9


# ============================================================
# ENTROPY OUTPUT IN kJ/(kg*K)
# ============================================================

def test_specific_entropy_kj():

    calculator = (
        SpecificEntropyChangeCalculator()
    )


    result = calculator.calculate(

        specific_heat_cp=1005,

        gas_constant=287,

        temperature_initial=300,

        temperature_final=600,

        pressure_initial=100000,

        pressure_final=100000,

        entropy_output_unit="kJ/(kg*K)",

    )


    expected = (

        1005
        * math.log(2)
        / 1000

    )


    assert abs(

        result[
            "specific_entropy_change"
        ]

        - expected

    ) < 1e-12


# ============================================================
# ISENTROPIC PRESSURE-TEMPERATURE
# ============================================================

def test_isentropic_pressure_temperature():

    calculator = (
        IsentropicPressureTemperatureCalculator()
    )


    cp = 1005.0

    R = 287.0

    cv = cp - R

    gamma = cp / cv


    result = calculator.calculate(

        pressure_initial=100000,

        temperature_initial=300,

        temperature_final=600,

        gamma=gamma,

    )


    expected = (

        100000

        *

        (600 / 300)

        ** (

            gamma
            /
            (gamma - 1.0)

        )

    )


    assert abs(

        result[
            "pressure_final_si"
        ]

        - expected

    ) < 1e-9


# ============================================================
# ISENTROPIC PRESSURE-VOLUME
# ============================================================

def test_isentropic_pressure_volume():

    calculator = (
        IsentropicPressureVolumeCalculator()
    )


    cp = 1005.0

    R = 287.0

    cv = cp - R

    gamma = cp / cv


    result = calculator.calculate(

        pressure_initial=100000,

        volume_initial=1,

        volume_final=2,

        gamma=gamma,

    )


    expected = (

        100000

        *

        (1 / 2)

        ** gamma

    )


    assert abs(

        result[
            "pressure_final_si"
        ]

        - expected

    ) < 1e-12


# ============================================================
# ISENTROPIC TEMPERATURE-VOLUME
# ============================================================

def test_isentropic_temperature_volume():

    calculator = (
        IsentropicTemperatureVolumeCalculator()
    )


    cp = 1005.0

    R = 287.0

    cv = cp - R

    gamma = cp / cv


    result = calculator.calculate(

        temperature_initial=300,

        volume_initial=1,

        volume_final=2,

        gamma=gamma,

    )


    expected = (

        300

        *

        (1 / 2)

        ** (

            gamma - 1.0

        )

    )


    assert abs(

        result[
            "temperature_final_si"
        ]

        - expected

    ) < 1e-12


# ============================================================
# CELSIUS TEMPERATURE SUPPORT
# ============================================================

def test_isentropic_temperature_celsius():

    calculator = (
        IsentropicTemperatureVolumeCalculator()
    )


    cp = 1005.0

    R = 287.0

    cv = cp - R

    gamma = cp / cv


    result = calculator.calculate(

        temperature_initial=26.85,

        volume_initial=1,

        volume_final=2,

        gamma=gamma,

        temperature_unit="C",

        temperature_output_unit="C",

    )


    expected_kelvin = (

        300

        *

        (1 / 2)

        ** (

            gamma - 1.0

        )

    )


    expected_celsius = (

        expected_kelvin
        - 273.15

    )


    assert abs(

        result[
            "temperature_final"
        ]

        - expected_celsius

    ) < 1e-12


# ============================================================
# PRESSURE OUTPUT UNIT
# ============================================================

def test_isentropic_pressure_kpa():

    calculator = (
        IsentropicPressureVolumeCalculator()
    )


    cp = 1005.0

    R = 287.0

    cv = cp - R

    gamma = cp / cv


    result = calculator.calculate(

        pressure_initial=1,

        volume_initial=1,

        volume_final=2,

        gamma=gamma,

        pressure_unit="bar",

        pressure_output_unit="kPa",

    )


    expected = (

        100

        *

        (1 / 2)

        ** gamma

    )


    assert abs(

        result[
            "pressure_final"
        ]

        - expected

    ) < 1e-12


# ============================================================
# INVALID GAMMA
# ============================================================

def test_invalid_gamma():

    calculator = (
        IsentropicPressureVolumeCalculator()
    )


    try:

        calculator.calculate(

            pressure_initial=100000,

            volume_initial=1,

            volume_final=2,

            gamma=1,

        )

    except ValueError:

        return


    raise AssertionError(
        "gamma <= 1 should fail."
    )


# ============================================================
# INVALID PRESSURE
# ============================================================

def test_invalid_entropy_pressure():

    calculator = (
        SpecificEntropyChangeCalculator()
    )


    try:

        calculator.calculate(

            specific_heat_cp=1005,

            gas_constant=287,

            temperature_initial=300,

            temperature_final=600,

            pressure_initial=0,

            pressure_final=100000,

        )

    except ValueError:

        return


    raise AssertionError(
        "Non-positive pressure should fail."
    )
