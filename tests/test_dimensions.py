
import pytest

from backend.core.dimensions import (
    Dimension,
    DIMENSIONLESS,
    MASS,
    LENGTH,
    TIME,
    AREA,
    VOLUME,
    VELOCITY,
    ACCELERATION,
    FORCE,
    PRESSURE,
    ENERGY,
    POWER,
    DENSITY,
    DYNAMIC_VISCOSITY,
    FLOW_RATE,
    THERMAL_CONDUCTIVITY,
    HEAT_TRANSFER_COEFFICIENT,
    THERMAL_RESISTANCE,
    dimensions_match,
    get_dimension,
    validate_dimensions,
)

from backend.core.dimensional_validation import (
    validate_equation,
    validate_sum,
)


# ============================================================
# BASIC DIMENSION OPERATIONS
# ============================================================

def test_dimension_multiplication():

    result = MASS * VELOCITY

    expected = (
        Dimension(
            mass=1,
            length=1,
            time=-1,
        )
    )

    assert result == expected


def test_dimension_division():

    result = LENGTH / TIME

    assert result == VELOCITY


def test_dimension_power():

    result = LENGTH ** 2

    assert result == AREA


def test_dimensionless():

    result = LENGTH / LENGTH

    assert result == DIMENSIONLESS


# ============================================================
# DERIVED DIMENSIONS
# ============================================================

def test_area_dimension():

    assert AREA == (
        LENGTH ** 2
    )


def test_volume_dimension():

    assert VOLUME == (
        LENGTH ** 3
    )


def test_velocity_dimension():

    assert VELOCITY == (
        LENGTH / TIME
    )


def test_acceleration_dimension():

    assert ACCELERATION == (
        LENGTH
        / (TIME ** 2)
    )


def test_force_dimension():

    assert FORCE == (
        MASS
        * ACCELERATION
    )


def test_pressure_dimension():

    assert PRESSURE == (
        FORCE / AREA
    )


def test_energy_dimension():

    assert ENERGY == (
        FORCE * LENGTH
    )


def test_power_dimension():

    assert POWER == (
        ENERGY / TIME
    )


def test_density_dimension():

    assert DENSITY == (
        MASS / VOLUME
    )


def test_dynamic_viscosity_dimension():

    assert DYNAMIC_VISCOSITY == (
        PRESSURE * TIME
    )


def test_flow_rate_dimension():

    assert FLOW_RATE == (
        VOLUME / TIME
    )


# ============================================================
# HEAT TRANSFER DIMENSIONS
# ============================================================

def test_thermal_conductivity_dimension():

    expected = (
        POWER
        / (
            LENGTH
            * Dimension(
                temperature=1,
            )
        )
    )

    assert (
        THERMAL_CONDUCTIVITY
        == expected
    )


def test_heat_transfer_coefficient_dimension():

    expected = (
        POWER
        / (
            AREA
            * Dimension(
                temperature=1,
            )
        )
    )

    assert (
        HEAT_TRANSFER_COEFFICIENT
        == expected
    )


def test_thermal_resistance_dimension():

    expected = (
        Dimension(
            temperature=1,
        )
        / POWER
    )

    assert (
        THERMAL_RESISTANCE
        == expected
    )


# ============================================================
# DIMENSION LOOKUP
# ============================================================

def test_dimension_lookup():

    assert (
        get_dimension("pressure")
        == PRESSURE
    )


def test_unknown_dimension():

    with pytest.raises(
        ValueError
    ):

        get_dimension(
            "not_a_dimension"
        )


# ============================================================
# DIMENSION MATCHING
# ============================================================

def test_dimensions_match():

    assert dimensions_match(
        PRESSURE,
        FORCE / AREA,
    )


# ============================================================
# VALIDATION
# ============================================================

def test_validate_dimensions():

    assert validate_dimensions(
        PRESSURE,
        FORCE / AREA,
    )


def test_invalid_dimensions():

    with pytest.raises(
        ValueError
    ):

        validate_dimensions(
            PRESSURE,
            ENERGY,
        )


# ============================================================
# EQUATION VALIDATION
# ============================================================

def test_valid_equation():

    assert validate_equation(

        PRESSURE,

        FORCE / AREA,

    )


def test_invalid_equation():

    with pytest.raises(
        ValueError
    ):

        validate_equation(

            PRESSURE,

            ENERGY,

        )


# ============================================================
# SUM VALIDATION
# ============================================================

def test_valid_sum():

    assert validate_sum(

        PRESSURE,

        PRESSURE,

        PRESSURE,

    )


def test_invalid_sum():

    with pytest.raises(
        ValueError
    ):

        validate_sum(

            PRESSURE,

            ENERGY,

        )
