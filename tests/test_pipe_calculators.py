
import math

from backend.calculators.fluid.pipe_geometry import (
    circular_area,
    diameter_from_area,
)

from backend.calculators.fluid.pipe_velocity import (
    PipeVelocityCalculator,
)

from backend.calculators.fluid.pipe_diameter import (
    PipeDiameterCalculator,
)


# ============================================================
# CIRCULAR AREA
# ============================================================

def test_circular_area():

    result = circular_area(
        0.1
    )

    expected = (
        math.pi
        * 0.1 ** 2
        / 4
    )

    assert abs(
        result - expected
    ) < 1e-12


# ============================================================
# DIAMETER FROM AREA
# ============================================================

def test_diameter_from_area():

    diameter = 0.1

    area = circular_area(
        diameter
    )

    result = diameter_from_area(
        area
    )

    assert abs(
        result - diameter
    ) < 1e-12


# ============================================================
# PIPE VELOCITY
# ============================================================

def test_pipe_velocity():

    calculator = PipeVelocityCalculator()

    result = calculator.calculate(

        flow_rate=0.01,

        diameter=0.1,

    )

    expected_area = (
        math.pi
        * 0.1 ** 2
        / 4
    )

    expected_velocity = (
        0.01 / expected_area
    )

    assert abs(
        result["velocity_si"]
        - expected_velocity
    ) < 1e-12


# ============================================================
# PIPE VELOCITY WITH ENGINEERING UNITS
# ============================================================

def test_pipe_velocity_units():

    calculator = PipeVelocityCalculator()

    result = calculator.calculate(

        flow_rate=600,

        diameter=100,

        flow_rate_unit="L/min",

        diameter_unit="mm",

        velocity_output_unit="m/s",
    )

    expected_velocity = (
        0.01
        / (
            math.pi
            * 0.1 ** 2
            / 4
        )
    )

    assert abs(
        result["velocity"]
        - expected_velocity
    ) < 1e-12


# ============================================================
# PIPE DIAMETER
# ============================================================

def test_pipe_diameter():

    calculator = PipeDiameterCalculator()

    result = calculator.calculate(

        flow_rate=0.01,

        velocity=2,
    )

    expected = math.sqrt(
        4
        * 0.01
        / (
            math.pi
            * 2
        )
    )

    assert abs(
        result["diameter_si"]
        - expected
    ) < 1e-12


# ============================================================
# PIPE DIAMETER IN MILLIMETERS
# ============================================================

def test_pipe_diameter_mm():

    calculator = PipeDiameterCalculator()

    result = calculator.calculate(

        flow_rate=0.01,

        velocity=2,

        diameter_output_unit="mm",
    )

    expected = math.sqrt(
        4
        * 0.01
        / (
            math.pi
            * 2
        )
    )

    assert abs(
        result["diameter"]
        - expected * 1000
    ) < 1e-9


# ============================================================
# INVALID VELOCITY
# ============================================================

def test_invalid_pipe_velocity():

    calculator = PipeVelocityCalculator()

    try:

        calculator.calculate(
            flow_rate=0.01,
            diameter=0.0,
        )

    except ValueError:

        return

    raise AssertionError(
        "Zero diameter should raise ValueError."
    )
