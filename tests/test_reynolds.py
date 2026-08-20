
from backend.calculators.fluid.reynolds import (
    ReynoldsNumberCalculator,
    calculate_reynolds_number,
)


# ============================================================
# BASIC SI CALCULATION
# ============================================================

def test_reynolds_number():

    result = calculate_reynolds_number(
        density=1000,
        velocity=1,
        diameter=0.05,
        dynamic_viscosity=0.001,
    )

    assert result["reynolds_number"] == 50000

    assert result["flow_regime"] == "Turbulent"


# ============================================================
# LAMINAR
# ============================================================

def test_laminar_flow():

    result = calculate_reynolds_number(
        density=1000,
        velocity=0.01,
        diameter=0.01,
        dynamic_viscosity=0.001,
    )

    assert result["reynolds_number"] == 100

    assert result["flow_regime"] == "Laminar"


# ============================================================
# TRANSITIONAL
# ============================================================

def test_transitional_flow():

    result = calculate_reynolds_number(
        density=1000,
        velocity=0.7,
        diameter=0.005,
        dynamic_viscosity=0.001,
    )

    assert result["reynolds_number"] == 3500

    assert result["flow_regime"] == "Transitional"


# ============================================================
# MILLIMETER / KM-H / G-CM3 / cP
# ============================================================

def test_engineering_units():

    calculator = ReynoldsNumberCalculator()

    result = calculator.calculate(

        density=1,
        velocity=36,
        diameter=50,
        dynamic_viscosity=1,

        density_unit="g/cm^3",
        velocity_unit="km/h",
        diameter_unit="mm",
        dynamic_viscosity_unit="cP",
    )

    assert abs(
        result["reynolds_number"] - 500000
    ) < 1e-9

    assert result["flow_regime"] == "Turbulent"


# ============================================================
# CHECK SI CONVERSION VALUES
# ============================================================

def test_si_values():

    calculator = ReynoldsNumberCalculator()

    result = calculator.calculate(

        density=1,
        velocity=36,
        diameter=50,
        dynamic_viscosity=1,

        density_unit="g/cm^3",
        velocity_unit="km/h",
        diameter_unit="mm",
        dynamic_viscosity_unit="cP",
    )

    si = result["si_values"]

    assert si["density"] == 1000

    assert si["velocity"] == 10

    assert si["diameter"] == 0.05

    assert si["dynamic_viscosity"] == 0.001
