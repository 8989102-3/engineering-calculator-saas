
import math

from backend.calculators.heat_transfer.cylindrical_wall import (
    CylindricalWallConductionCalculator,
)

from backend.calculators.heat_transfer.spherical_wall import (
    SphericalWallConductionCalculator,
)


# ============================================================
# CYLINDRICAL WALL
# ============================================================

def test_cylindrical_wall():

    calculator = (
        CylindricalWallConductionCalculator()
    )


    result = calculator.calculate(

        thermal_conductivity=10,

        inner_radius=0.05,

        outer_radius=0.10,

        length=1.0,

        temperature_inner=100,

        temperature_outer=20,

    )


    expected_resistance = (

        math.log(
            0.10 / 0.05
        )

        /

        (
            2
            * math.pi
            * 10
            * 1
        )

    )


    expected_heat_rate = (
        80
        / expected_resistance
    )


    assert abs(
        result["thermal_resistance"]
        - expected_resistance
    ) < 1e-12


    assert abs(
        result["heat_rate_si"]
        - expected_heat_rate
    ) < 1e-10


# ============================================================
# CYLINDRICAL WALL WITH ENGINEERING UNITS
# ============================================================

def test_cylindrical_wall_units():

    calculator = (
        CylindricalWallConductionCalculator()
    )


    result = calculator.calculate(

        thermal_conductivity=10,

        inner_radius=50,

        outer_radius=100,

        length=1000,

        temperature_inner=100,

        temperature_outer=20,

        radius_unit="mm",

        length_unit="mm",

        heat_rate_output_unit="kW",

    )


    expected_resistance = (

        math.log(2)

        /

        (
            2
            * math.pi
            * 10
            * 1
        )

    )


    expected = (
        80
        / expected_resistance
        / 1000
    )


    assert abs(
        result["heat_rate"]
        - expected
    ) < 1e-10


# ============================================================
# SPHERICAL WALL
# ============================================================

def test_spherical_wall():

    calculator = (
        SphericalWallConductionCalculator()
    )


    result = calculator.calculate(

        thermal_conductivity=10,

        inner_radius=0.05,

        outer_radius=0.10,

        temperature_inner=100,

        temperature_outer=20,

    )


    expected_resistance = (

        1
        / (
            4
            * math.pi
            * 10
        )

        *

        (
            1 / 0.05
            - 1 / 0.10
        )

    )


    expected_heat_rate = (
        80
        / expected_resistance
    )


    assert abs(
        result["thermal_resistance"]
        - expected_resistance
    ) < 1e-12


    assert abs(
        result["heat_rate_si"]
        - expected_heat_rate
    ) < 1e-10


# ============================================================
# SPHERICAL WALL WITH ENGINEERING UNITS
# ============================================================

def test_spherical_wall_units():

    calculator = (
        SphericalWallConductionCalculator()
    )


    result = calculator.calculate(

        thermal_conductivity=10,

        inner_radius=50,

        outer_radius=100,

        temperature_inner=100,

        temperature_outer=20,

        radius_unit="mm",

        heat_rate_output_unit="kW",

    )


    expected_resistance = (

        1
        / (
            4
            * math.pi
            * 10
        )

        *

        (
            1 / 0.05
            - 1 / 0.10
        )

    )


    expected = (
        80
        / expected_resistance
        / 1000
    )


    assert abs(
        result["heat_rate"]
        - expected
    ) < 1e-10


# ============================================================
# INVALID CYLINDRICAL RADII
# ============================================================

def test_invalid_cylindrical_radii():

    calculator = (
        CylindricalWallConductionCalculator()
    )


    try:

        calculator.calculate(

            thermal_conductivity=10,

            inner_radius=0.1,

            outer_radius=0.05,

            length=1,

            temperature_inner=100,

            temperature_outer=20,

        )

    except ValueError:

        return


    raise AssertionError(
        "outer_radius <= inner_radius "
        "should raise ValueError."
    )


# ============================================================
# INVALID SPHERICAL RADII
# ============================================================

def test_invalid_spherical_radii():

    calculator = (
        SphericalWallConductionCalculator()
    )


    try:

        calculator.calculate(

            thermal_conductivity=10,

            inner_radius=0.1,

            outer_radius=0.05,

            temperature_inner=100,

            temperature_outer=20,

        )

    except ValueError:

        return


    raise AssertionError(
        "outer_radius <= inner_radius "
        "should raise ValueError."
    )
