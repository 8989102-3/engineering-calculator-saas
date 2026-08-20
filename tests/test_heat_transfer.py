
from backend.calculators.heat_transfer.plane_wall_conduction import (
    PlaneWallConductionCalculator,
)

from backend.calculators.heat_transfer.plane_wall_resistance import (
    PlaneWallResistanceCalculator,
)

from backend.calculators.heat_transfer.newton_cooling import (
    NewtonCoolingCalculator,
)


# ============================================================
# PLANE WALL CONDUCTION
# ============================================================

def test_plane_wall_conduction():

    calculator = (
        PlaneWallConductionCalculator()
    )

    result = calculator.calculate(

        thermal_conductivity=10,

        area=2,

        temperature_hot=100,

        temperature_cold=20,

        thickness=0.1,

    )

    expected = (
        10
        * 2
        * (100 - 20)
        / 0.1
    )

    assert abs(
        result["heat_rate_si"]
        - expected
    ) < 1e-12


# ============================================================
# PLANE WALL CONDUCTION WITH ENGINEERING UNITS
# ============================================================

def test_plane_wall_conduction_units():

    calculator = (
        PlaneWallConductionCalculator()
    )

    result = calculator.calculate(

        thermal_conductivity=10,

        area=20000,

        temperature_hot=100,

        temperature_cold=20,

        thickness=100,

        area_unit="cm^2",

        thickness_unit="mm",

        heat_rate_output_unit="kW",

    )

    # --------------------------------------------------------
    # Manual verification:
    #
    # Area:
    #
    # 20000 cm² = 2 m²
    #
    # Thickness:
    #
    # 100 mm = 0.1 m
    #
    # Temperature difference:
    #
    # ΔT = 100 - 20 = 80 K
    #
    # Fourier's law:
    #
    # Q_dot = k A ΔT / L
    #
    #       = 10 * 2 * 80 / 0.1
    #
    #       = 16000 W
    #
    #       = 16 kW
    # --------------------------------------------------------

    expected_kw = 16.0

    assert abs(
        result["heat_rate"]
        - expected_kw
    ) < 1e-12

    assert (
        result["heat_rate_unit"]
        == "kW"
    )


# ============================================================
# PLANE WALL THERMAL RESISTANCE
# ============================================================

def test_plane_wall_resistance():

    calculator = (
        PlaneWallResistanceCalculator()
    )

    result = calculator.calculate(

        thermal_conductivity=10,

        area=2,

        thickness=0.1,

    )

    expected = (
        0.1
        / (
            10
            * 2
        )
    )

    assert abs(
        result["thermal_resistance"]
        - expected
    ) < 1e-12


# ============================================================
# NEWTON COOLING
# ============================================================

def test_newton_cooling():

    calculator = (
        NewtonCoolingCalculator()
    )

    result = calculator.calculate(

        heat_transfer_coefficient=100,

        area=2,

        surface_temperature=80,

        fluid_temperature=20,

    )

    expected = (
        100
        * 2
        * (80 - 20)
    )

    assert abs(
        result["heat_rate_si"]
        - expected
    ) < 1e-12


# ============================================================
# NEWTON COOLING WITH AREA UNITS
# ============================================================

def test_newton_cooling_area_units():

    calculator = (
        NewtonCoolingCalculator()
    )

    result = calculator.calculate(

        heat_transfer_coefficient=100,

        area=20000,

        surface_temperature=80,

        fluid_temperature=20,

        area_unit="cm^2",

        heat_rate_output_unit="kW",

    )

    # 20000 cm² = 2 m²
    #
    # Q = 100 * 2 * 60
    #   = 12000 W
    #   = 12 kW

    expected = 12.0

    assert abs(
        result["heat_rate"]
        - expected
    ) < 1e-12


# ============================================================
# INVALID TEMPERATURE ORDER
# ============================================================

def test_invalid_conduction_temperature():

    calculator = (
        PlaneWallConductionCalculator()
    )

    try:

        calculator.calculate(

            thermal_conductivity=10,

            area=2,

            temperature_hot=20,

            temperature_cold=100,

            thickness=0.1,

        )

    except ValueError:

        return

    raise AssertionError(
        "Invalid temperature ordering "
        "should raise ValueError."
    )
