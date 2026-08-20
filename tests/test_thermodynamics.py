
import math

from backend.calculators.thermodynamics.ideal_gas import (
    IdealGasCalculator,
)

from backend.calculators.thermodynamics.specific_ideal_gas import (
    SpecificIdealGasCalculator,
)

from backend.calculators.thermodynamics.ideal_gas_density import (
    IdealGasDensityCalculator,
)


# ============================================================
# IDEAL GAS LAW
# ============================================================

def test_ideal_gas():

    calculator = IdealGasCalculator()


    result = calculator.calculate(

        pressure=101325,

        volume=0.024465,

        amount=1,

        temperature=300,

    )


    expected = (

        101325
        * 0.024465
        /
        (
            8.31446261815324
            * 300
        )

    )


    assert abs(
        result["amount"]
        - expected
    ) < 1e-9


# ============================================================
# IDEAL GAS ENGINEERING UNITS
# ============================================================

def test_ideal_gas_units():

    calculator = IdealGasCalculator()


    result = calculator.calculate(

        pressure=1,

        volume=24.465,

        amount=1,

        temperature=26.85,

        pressure_unit="bar",

        volume_unit="L",

        temperature_unit="C",

    )


    expected = (

        100000
        * 0.024465
        /
        (
            8.31446261815324
            * 300
        )

    )


    assert abs(
        result["amount"]
        - expected
    ) < 1e-9


# ============================================================
# SPECIFIC IDEAL GAS
# ============================================================

def test_specific_ideal_gas():

    calculator = (
        SpecificIdealGasCalculator()
    )


    result = calculator.calculate(

        pressure=101325,

        specific_gas_constant=287.05,

        temperature=300,

    )


    expected_specific_volume = (

        287.05
        * 300
        / 101325

    )


    expected_density = (
        1
        / expected_specific_volume
    )


    assert abs(
        result["specific_volume_si"]
        - expected_specific_volume
    ) < 1e-12


    assert abs(
        result["density_si"]
        - expected_density
    ) < 1e-12


# ============================================================
# IDEAL GAS DENSITY
# ============================================================

def test_ideal_gas_density():

    calculator = (
        IdealGasDensityCalculator()
    )


    result = calculator.calculate(

        pressure=101325,

        specific_gas_constant=287.05,

        temperature=300,

    )


    expected = (

        101325
        /
        (
            287.05
            * 300
        )

    )


    assert abs(
        result["density_si"]
        - expected
    ) < 1e-12


# ============================================================
# DENSITY CONSISTENCY
# ============================================================

def test_density_consistency():

    specific_calculator = (
        SpecificIdealGasCalculator()
    )

    density_calculator = (
        IdealGasDensityCalculator()
    )


    specific_result = (
        specific_calculator.calculate(

            pressure=200000,

            specific_gas_constant=287.05,

            temperature=400,

        )
    )


    density_result = (
        density_calculator.calculate(

            pressure=200000,

            specific_gas_constant=287.05,

            temperature=400,

        )
    )


    assert abs(

        specific_result["density_si"]
        - density_result["density_si"]

    ) < 1e-12


# ============================================================
# SPECIFIC VOLUME UNITS
# ============================================================

def test_specific_volume_units():

    calculator = (
        SpecificIdealGasCalculator()
    )


    result = calculator.calculate(

        pressure=101325,

        specific_gas_constant=287.05,

        temperature=300,

        specific_volume_output_unit="L/kg",

    )


    expected = (

        287.05
        * 300
        / 101325
        * 1000

    )


    assert abs(
        result["specific_volume"]
        - expected
    ) < 1e-9


# ============================================================
# INVALID TEMPERATURE
# ============================================================

def test_invalid_temperature():

    calculator = IdealGasCalculator()


    try:

        calculator.calculate(

            pressure=101325,

            volume=1,

            amount=1,

            temperature=0,

        )

    except ValueError:

        return


    raise AssertionError(
        "Zero Kelvin should raise ValueError."
    )


# ============================================================
# INVALID PRESSURE
# ============================================================

def test_invalid_pressure():

    calculator = (
        IdealGasDensityCalculator()
    )


    try:

        calculator.calculate(

            pressure=0,

            specific_gas_constant=287.05,

            temperature=300,

        )

    except ValueError:

        return


    raise AssertionError(
        "Zero pressure should raise ValueError."
    )
