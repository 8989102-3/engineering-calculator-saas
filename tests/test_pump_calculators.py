
from backend.calculators.fluid.pressure_head import (
    HydraulicHeadCalculator,
    PressureFromHeadCalculator,
)

from backend.calculators.fluid.pump_power import (
    PumpPowerCalculator,
)


# ============================================================
# HYDRAULIC HEAD
# ============================================================

def test_hydraulic_head():

    calculator = HydraulicHeadCalculator()

    result = calculator.calculate(

        pressure=9810,

        density=1000,

    )


    expected = (
        9810
        / (
            1000
            * 9.80665
        )
    )


    assert abs(
        result["head_si"]
        - expected
    ) < 1e-12


# ============================================================
# PRESSURE FROM HEAD
# ============================================================

def test_pressure_from_head():

    calculator = PressureFromHeadCalculator()

    result = calculator.calculate(

        head=10,

        density=1000,

    )


    expected = (
        1000
        * 9.80665
        * 10
    )


    assert abs(
        result["pressure_si"]
        - expected
    ) < 1e-9


# ============================================================
# PRESSURE / HEAD ROUND TRIP
# ============================================================

def test_pressure_head_round_trip():

    head_calculator = (
        HydraulicHeadCalculator()
    )

    pressure_calculator = (
        PressureFromHeadCalculator()
    )


    head = 25.0


    pressure = (
        pressure_calculator.calculate(
            head=head,
            density=1000,
        )
    )


    recovered_head = (
        head_calculator.calculate(
            pressure=pressure["pressure"],
            density=1000,
            pressure_unit="Pa",
        )
    )


    assert abs(
        recovered_head["head"]
        - head
    ) < 1e-12


# ============================================================
# HYDRAULIC PUMP POWER
# ============================================================

def test_pump_power():

    calculator = PumpPowerCalculator()


    result = calculator.calculate(

        flow_rate=0.01,

        head=20,

        density=1000,

        efficiency=0.8,

    )


    hydraulic_expected = (

        1000
        * 9.80665
        * 0.01
        * 20

    )


    shaft_expected = (
        hydraulic_expected
        / 0.8
    )


    assert abs(
        result["hydraulic_power_si"]
        - hydraulic_expected
    ) < 1e-10


    assert abs(
        result["shaft_power_si"]
        - shaft_expected
    ) < 1e-10


# ============================================================
# PUMP POWER ENGINEERING UNITS
# ============================================================

def test_pump_power_units():

    calculator = PumpPowerCalculator()


    result = calculator.calculate(

        flow_rate=600,

        head=20,

        density=1,

        efficiency=0.8,

        flow_rate_unit="L/min",

        density_unit="g/cm^3",

        power_output_unit="kW",

    )


    hydraulic_expected = (

        1000
        * 9.80665
        * 0.01
        * 20
        / 1000

    )


    shaft_expected = (
        hydraulic_expected
        / 0.8
    )


    assert abs(
        result["hydraulic_power"]
        - hydraulic_expected
    ) < 1e-10


    assert abs(
        result["shaft_power"]
        - shaft_expected
    ) < 1e-10


# ============================================================
# INVALID EFFICIENCY
# ============================================================

def test_invalid_efficiency():

    calculator = PumpPowerCalculator()


    try:

        calculator.calculate(

            flow_rate=0.01,

            head=20,

            density=1000,

            efficiency=1.2,

        )

    except ValueError:

        return


    raise AssertionError(
        "Efficiency > 1 should raise ValueError."
    )
