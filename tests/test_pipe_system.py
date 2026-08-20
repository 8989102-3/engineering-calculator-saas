
from backend.calculators.fluid.minor_loss import (
    MinorLossCalculator,
)

from backend.calculators.fluid.pipe_system_head_loss import (
    PipeSystemHeadLossCalculator,
)


# ============================================================
# MINOR LOSS
# ============================================================

def test_minor_loss():

    result = MinorLossCalculator.calculate(

        loss_coefficient=2.0,

        velocity=10.0,

    )


    expected = (
        2.0
        * 10.0 ** 2
        / (
            2
            * 9.80665
        )
    )


    assert abs(
        result["head_loss"]
        - expected
    ) < 1e-12


# ============================================================
# MAJOR LOSS ONLY
# ============================================================

def test_major_pipe_loss():

    calculator = (
        PipeSystemHeadLossCalculator()
    )


    result = calculator.calculate(

        friction_factor=0.02,

        pipe_length=100,

        diameter=0.1,

        velocity=2,

        density=1000,

    )


    velocity_head = (
        2 ** 2
        / (
            2
            * 9.80665
        )
    )


    expected = (
        0.02
        * (
            100
            / 0.1
        )
        * velocity_head
    )


    assert abs(
        result["major_head_loss"]
        - expected
    ) < 1e-12


    assert abs(
        result["total_head_loss"]
        - expected
    ) < 1e-12


# ============================================================
# MAJOR + MINOR LOSS
# ============================================================

def test_major_and_minor_losses():

    calculator = (
        PipeSystemHeadLossCalculator()
    )


    result = calculator.calculate(

        friction_factor=0.02,

        pipe_length=100,

        diameter=0.1,

        velocity=2,

        density=1000,

        minor_loss_coefficients=[
            1.0,
            0.5,
            2.0,
        ],

    )


    velocity_head = (
        2 ** 2
        / (
            2
            * 9.80665
        )
    )


    major = (
        0.02
        * (
            100
            / 0.1
        )
        * velocity_head
    )


    minor = (
        (
            1.0
            + 0.5
            + 2.0
        )
        * velocity_head
    )


    expected_total = (
        major
        + minor
    )


    assert abs(
        result["major_head_loss"]
        - major
    ) < 1e-12


    assert abs(
        result["minor_head_loss"]
        - minor
    ) < 1e-12


    assert abs(
        result["total_head_loss"]
        - expected_total
    ) < 1e-12


# ============================================================
# PRESSURE LOSS
# ============================================================

def test_pressure_loss():

    calculator = (
        PipeSystemHeadLossCalculator()
    )


    result = calculator.calculate(

        friction_factor=0.02,

        pipe_length=100,

        diameter=0.1,

        velocity=2,

        density=1000,

    )


    expected_pressure = (

        1000
        * 9.80665
        * result["total_head_loss_si"]

    )


    assert abs(
        result["pressure_loss_si"]
        - expected_pressure
    ) < 1e-9


# ============================================================
# ENGINEERING UNITS
# ============================================================

def test_pipe_system_units():

    calculator = (
        PipeSystemHeadLossCalculator()
    )


    result = calculator.calculate(

        friction_factor=0.02,

        pipe_length=100,

        diameter=100,

        velocity=7.2,

        density=1,

        minor_loss_coefficients=[
            1.0,
            2.0,
        ],

        pipe_length_unit="m",

        diameter_unit="mm",

        velocity_unit="km/h",

        density_unit="g/cm^3",

        head_output_unit="m",

        pressure_output_unit="kPa",

    )


    velocity_si = 2.0

    velocity_head = (
        velocity_si ** 2
        / (
            2
            * 9.80665
        )
    )


    major = (
        0.02
        * (
            100
            / 0.1
        )
        * velocity_head
    )


    minor = (
        3.0
        * velocity_head
    )


    expected_head = (
        major
        + minor
    )


    expected_pressure = (
        1000
        * 9.80665
        * expected_head
        / 1000
    )


    assert abs(
        result["total_head_loss"]
        - expected_head
    ) < 1e-12


    assert abs(
        result["pressure_loss"]
        - expected_pressure
    ) < 1e-9


# ============================================================
# INVALID MINOR LOSS
# ============================================================

def test_invalid_minor_loss():

    calculator = (
        PipeSystemHeadLossCalculator()
    )


    try:

        calculator.calculate(

            friction_factor=0.02,

            pipe_length=100,

            diameter=0.1,

            velocity=2,

            density=1000,

            minor_loss_coefficients=[
                -1.0
            ],

        )

    except ValueError:

        return


    raise AssertionError(
        "Negative K should raise ValueError."
    )
