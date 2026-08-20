
from backend.calculators.fluid.friction_factor import (
    FrictionFactorCalculator,
)


def test_laminar_friction_factor():

    calculator = FrictionFactorCalculator()

    result = calculator.calculate(
        reynolds_number=1000,
    )

    assert result["flow_regime"] == "Laminar"

    assert abs(
        result["friction_factor"]
        - 0.064
    ) < 1e-12


def test_turbulent_smooth_pipe():

    calculator = FrictionFactorCalculator()

    result = calculator.calculate(
        reynolds_number=100000,
        roughness=0,
        diameter=0.1,
    )

    # Expected value is approximately
    # 0.01799 for a smooth pipe.

    assert result["flow_regime"] == "Turbulent"

    assert abs(
        result["friction_factor"]
        - 0.01799
    ) < 1e-4


def test_turbulent_rough_pipe():

    calculator = FrictionFactorCalculator()

    result = calculator.calculate(
        reynolds_number=100000,
        roughness=0.0001,
        diameter=0.1,
    )

    assert result["flow_regime"] == "Turbulent"

    assert (
        result["friction_factor"] > 0
    )


def test_transitional_rejected():

    calculator = FrictionFactorCalculator()

    try:

        calculator.calculate(
            reynolds_number=3000
        )

    except ValueError:

        return

    raise AssertionError(
        "Transitional flow should "
        "raise ValueError."
    )


def test_darcy_auto_friction():

    from backend.calculators.fluid.darcy_weisbach import (
        DarcyWeisbachCalculator,
    )

    calculator = DarcyWeisbachCalculator()

    result = calculator.calculate(

        friction_factor=None,

        pipe_length=100,

        diameter=0.1,

        density=1000,

        velocity=2,

        reynolds_number=100000,

        roughness=0,

        pressure_output_unit="kPa",
    )

    assert (
        result["friction_method"]
        == "Colebrook-White"
    )

    assert (
        result["friction_factor"] > 0
    )

    assert (
        result["pressure_drop"] > 0
    )
