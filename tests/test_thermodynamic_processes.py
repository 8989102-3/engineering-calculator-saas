
from backend.calculators.thermodynamics.isothermal import (
    IsothermalProcessCalculator,
)

from backend.calculators.thermodynamics.isobaric import (
    IsobaricProcessCalculator,
)

from backend.calculators.thermodynamics.isochoric import (
    IsochoricProcessCalculator,
)

from backend.calculators.thermodynamics.polytropic import (
    PolytropicProcessCalculator,
)


# ============================================================
# ISOTHERMAL
# ============================================================

def test_isothermal_process():

    calculator = (
        IsothermalProcessCalculator()
    )


    result = calculator.calculate(

        pressure_initial=100000,

        volume_initial=1.0,

        volume_final=2.0,

    )


    assert abs(
        result["pressure_final_si"]
        - 50000
    ) < 1e-12


# ============================================================
# ISOTHERMAL UNIT-AWARE
# ============================================================

def test_isothermal_units():

    calculator = (
        IsothermalProcessCalculator()
    )


    result = calculator.calculate(

        pressure_initial=1,

        volume_initial=1000,

        volume_final=2000,

        pressure_unit="bar",

        volume_unit="L",

        pressure_output_unit="kPa",

    )


    assert abs(
        result["pressure_final"]
        - 50
    ) < 1e-12


# ============================================================
# ISOBARIC
# ============================================================

def test_isobaric_process():

    calculator = (
        IsobaricProcessCalculator()
    )


    result = calculator.calculate(

        volume_initial=1.0,

        temperature_initial=300,

        temperature_final=600,

    )


    assert abs(
        result["volume_final_si"]
        - 2.0
    ) < 1e-12


# ============================================================
# ISOBARIC TEMPERATURE UNITS
# ============================================================

def test_isobaric_temperature_units():

    calculator = (
        IsobaricProcessCalculator()
    )


    result = calculator.calculate(

        volume_initial=1,

        temperature_initial=26.85,

        temperature_final=326.85,

        volume_unit="m^3",

        temperature_unit="C",

    )


    assert abs(
        result["volume_final_si"]
        - 2.0
    ) < 1e-12


# ============================================================
# ISOCHORIC
# ============================================================

def test_isochoric_process():

    calculator = (
        IsochoricProcessCalculator()
    )


    result = calculator.calculate(

        pressure_initial=100000,

        temperature_initial=300,

        temperature_final=600,

    )


    assert abs(
        result["pressure_final_si"]
        - 200000
    ) < 1e-12


# ============================================================
# ISOCHORIC UNIT-AWARE
# ============================================================

def test_isochoric_units():

    calculator = (
        IsochoricProcessCalculator()
    )


    result = calculator.calculate(

        pressure_initial=1,

        temperature_initial=300,

        temperature_final=600,

        pressure_unit="bar",

        pressure_output_unit="kPa",

    )


    assert abs(
        result["pressure_final"]
        - 200
    ) < 1e-12


# ============================================================
# POLYTROPIC
# ============================================================

def test_polytropic_process():

    calculator = (
        PolytropicProcessCalculator()
    )


    result = calculator.calculate(

        pressure_initial=100000,

        volume_initial=1,

        volume_final=2,

        exponent=1,

    )


    assert abs(
        result["pressure_final_si"]
        - 50000
    ) < 1e-12


# ============================================================
# POLYTROPIC EXPONENT 1.4
# ============================================================

def test_polytropic_exponent():

    calculator = (
        PolytropicProcessCalculator()
    )


    result = calculator.calculate(

        pressure_initial=100000,

        volume_initial=1,

        volume_final=2,

        exponent=1.4,

    )


    expected = (
        100000
        * (1 / 2) ** 1.4
    )


    assert abs(
        result["pressure_final_si"]
        - expected
    ) < 1e-12


# ============================================================
# POLYTROPIC UNITS
# ============================================================

def test_polytropic_units():

    calculator = (
        PolytropicProcessCalculator()
    )


    result = calculator.calculate(

        pressure_initial=1,

        volume_initial=1000,

        volume_final=2000,

        exponent=1,

        pressure_unit="bar",

        volume_unit="L",

        pressure_output_unit="kPa",

    )


    assert abs(
        result["pressure_final"]
        - 50
    ) < 1e-12


# ============================================================
# INVALID ISOTHERMAL STATE
# ============================================================

def test_invalid_isothermal():

    calculator = (
        IsothermalProcessCalculator()
    )


    try:

        calculator.calculate(

            pressure_initial=0,

            volume_initial=1,

            volume_final=2,

        )

    except ValueError:

        return


    raise AssertionError(
        "Zero pressure should raise ValueError."
    )


# ============================================================
# INVALID ISOBARIC STATE
# ============================================================

def test_invalid_isobaric():

    calculator = (
        IsobaricProcessCalculator()
    )


    try:

        calculator.calculate(

            volume_initial=1,

            temperature_initial=0,

            temperature_final=300,

        )

    except ValueError:

        return


    raise AssertionError(
        "Zero temperature should raise ValueError."
    )
