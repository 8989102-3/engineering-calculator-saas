
import math

from backend.calculators.fluid.continuity import (
    ContinuityCalculator,
)

from backend.calculators.fluid.bernoulli import (
    BernoulliCalculator,
)

from backend.calculators.fluid.darcy_weisbach import (
    DarcyWeisbachCalculator,
)


# ============================================================
# CONTINUITY
# ============================================================

def test_continuity():

    calculator = ContinuityCalculator()

    result = calculator.calculate(
        diameter=0.1,
        velocity=2,
    )

    expected_area = (
        math.pi * 0.1 ** 2 / 4
    )

    expected_flow = expected_area * 2

    assert abs(
        result["cross_sectional_area"]
        - expected_area
    ) < 1e-12

    assert abs(
        result["flow_rate"]
        - expected_flow
    ) < 1e-12


# ============================================================
# CONTINUITY WITH ENGINEERING UNITS
# ============================================================

def test_continuity_units():

    calculator = ContinuityCalculator()

    result = calculator.calculate(
        diameter=100,
        velocity=36,
        diameter_unit="mm",
        velocity_unit="km/h",
    )

    expected = (
        math.pi
        * 0.1 ** 2
        / 4
        * 10
    )

    assert abs(
        result["flow_rate"] - expected
    ) < 1e-12


# ============================================================
# BERNOULLI
# ============================================================

def test_bernoulli():

    calculator = BernoulliCalculator()

    result = calculator.calculate(
        pressure_1=100000,
        velocity_1=10,
        elevation_1=10,
        velocity_2=5,
        elevation_2=5,
        density=1000,
    )

    expected = (
        100000
        + 1000 * 9.80665 * 5
        + 0.5 * 1000 * (100 - 25)
    )

    assert abs(
        result["pressure_2_si"]
        - expected
    ) < 1e-8


# ============================================================
# DARCY-WEISBACH
# ============================================================

def test_darcy_weisbach():

    calculator = DarcyWeisbachCalculator()

    result = calculator.calculate(
        friction_factor=0.02,
        pipe_length=100,
        diameter=0.1,
        density=1000,
        velocity=2,
    )

    expected = (
        0.02
        * (100 / 0.1)
        * (1000 * 2 ** 2 / 2)
    )

    assert abs(
        result["pressure_drop_si"]
        - expected
    ) < 1e-8


# ============================================================
# DARCY-WEISBACH WITH ENGINEERING UNITS
# ============================================================

def test_darcy_weisbach_units():

    calculator = DarcyWeisbachCalculator()

    result = calculator.calculate(

        friction_factor=0.02,

        pipe_length=100,

        diameter=100,

        density=1,

        velocity=7.2,

        pipe_length_unit="m",

        diameter_unit="mm",

        density_unit="g/cm^3",

        velocity_unit="km/h",

        pressure_output_unit="kPa",
    )

    # --------------------------------------------------------
    # Manual verification:
    #
    # D = 100 mm = 0.1 m
    # rho = 1 g/cm^3 = 1000 kg/m^3
    # v = 7.2 km/h = 2 m/s
    #
    # ΔP =
    # 0.02 * (100 / 0.1) *
    # (1000 * 2² / 2)
    #
    # ΔP = 40000 Pa
    #     = 40 kPa
    # --------------------------------------------------------

    expected_pressure_drop_kpa = 40.0

    assert abs(
        result["pressure_drop"]
        - expected_pressure_drop_kpa
    ) < 1e-10

    assert (
        result["pressure_drop_unit"]
        == "kPa"
    )
