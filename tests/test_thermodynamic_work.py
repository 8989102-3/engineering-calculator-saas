
from backend.calculators.thermodynamics.work import (
    BoundaryWorkCalculator,
    IsothermalWorkCalculator,
    IsobaricWorkCalculator,
    IsochoricWorkCalculator,
    PolytropicWorkCalculator,
)

from backend.calculators.thermodynamics.first_law import (
    FirstLawCalculator,
    InternalEnergyChangeCalculator,
)


# ============================================================
# CONSTANT-PRESSURE WORK
# ============================================================

def test_boundary_work():

    calculator = BoundaryWorkCalculator()


    result = calculator.calculate(

        pressure=100000,

        volume_initial=1,

        volume_final=2,

    )


    assert abs(
        result["work_si"]
        - 100000
    ) < 1e-12


# ============================================================
# CONSTANT-PRESSURE UNIT TEST
# ============================================================

def test_boundary_work_units():

    calculator = BoundaryWorkCalculator()


    result = calculator.calculate(

        pressure=1,

        volume_initial=1000,

        volume_final=2000,

        pressure_unit="bar",

        volume_unit="L",

        work_output_unit="kJ",

    )


    assert abs(
        result["work"]
        - 100
    ) < 1e-12


# ============================================================
# ISOTHERMAL WORK
# ============================================================

def test_isothermal_work():

    calculator = (
        IsothermalWorkCalculator()
    )


    import math


    result = calculator.calculate(

        pressure_initial=100000,

        volume_initial=1,

        volume_final=2,

    )


    expected = (
        100000
        * math.log(2)
    )


    assert abs(
        result["work_si"]
        - expected
    ) < 1e-12


# ============================================================
# ISOBARIC WORK
# ============================================================

def test_isobaric_work():

    calculator = (
        IsobaricWorkCalculator()
    )


    result = calculator.calculate(

        pressure=200000,

        volume_initial=1,

        volume_final=1.5,

    )


    assert abs(
        result["work_si"]
        - 100000
    ) < 1e-12


# ============================================================
# ISOCHORIC WORK
# ============================================================

def test_isochoric_work():

    calculator = (
        IsochoricWorkCalculator()
    )


    result = calculator.calculate()


    assert result["work_si"] == 0.0


# ============================================================
# ISOCHORIC OUTPUT UNIT
# ============================================================

def test_isochoric_work_kj():

    calculator = (
        IsochoricWorkCalculator()
    )


    result = calculator.calculate(

        work_output_unit="kJ",

    )


    assert result["work"] == 0.0


# ============================================================
# POLYTROPIC n = 1
# ============================================================

def test_polytropic_work_isothermal():

    calculator = (
        PolytropicWorkCalculator()
    )


    result = calculator.calculate(

        pressure_initial=100000,

        volume_initial=1,

        volume_final=2,

        exponent=1,

    )


    import math


    expected = (
        100000
        * math.log(2)
    )


    assert abs(
        result["work_si"]
        - expected
    ) < 1e-12


# ============================================================
# POLYTROPIC n = 1.4
# ============================================================

def test_polytropic_work():

    calculator = (
        PolytropicWorkCalculator()
    )


    result = calculator.calculate(

        pressure_initial=100000,

        volume_initial=1,

        volume_final=2,

        exponent=1.4,

    )


    p2 = (
        100000
        * (1 / 2) ** 1.4
    )


    expected = (
        (
            p2 * 2
        )
        -
        100000
    ) / (
        1 - 1.4
    )


    assert abs(
        result["work_si"]
        - expected
    ) < 1e-12


# ============================================================
# FIRST LAW
# ============================================================

def test_first_law():

    calculator = (
        FirstLawCalculator()
    )


    result = calculator.calculate(

        internal_energy_change=5000,

        work=2000,

    )


    assert abs(
        result["heat_si"]
        - 7000
    ) < 1e-12


# ============================================================
# FIRST LAW WITH kJ
# ============================================================

def test_first_law_kj():

    calculator = (
        FirstLawCalculator()
    )


    result = calculator.calculate(

        internal_energy_change=5,

        work=2,

        energy_input_unit="kJ",

        energy_output_unit="J",

    )


    assert abs(
        result["heat"]
        - 7000
    ) < 1e-12


# ============================================================
# INTERNAL ENERGY
# ============================================================

def test_internal_energy_change():

    calculator = (
        InternalEnergyChangeCalculator()
    )


    result = calculator.calculate(

        mass=2,

        specific_heat=1000,

        temperature_initial=300,

        temperature_final=400,

    )


    assert abs(
        result["internal_energy_change_si"]
        - 200000
    ) < 1e-12


# ============================================================
# INTERNAL ENERGY TEMPERATURE UNITS
# ============================================================

def test_internal_energy_temperature_units():

    calculator = (
        InternalEnergyChangeCalculator()
    )


    result = calculator.calculate(

        mass=1,

        specific_heat=1000,

        temperature_initial=27,

        temperature_final=127,

        temperature_unit="C",

        energy_output_unit="kJ",

    )


    assert abs(
        result["internal_energy_change"]
        - 100
    ) < 1e-12


# ============================================================
# NEGATIVE EXPANSION/COMPRESSION WORK
# ============================================================

def test_compression_work_negative():

    calculator = BoundaryWorkCalculator()


    result = calculator.calculate(

        pressure=100000,

        volume_initial=2,

        volume_final=1,

    )


    assert abs(
        result["work_si"]
        + 100000
    ) < 1e-12
