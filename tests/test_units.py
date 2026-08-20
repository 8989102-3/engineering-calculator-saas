
import pytest

from backend.units import unit_system
from backend.units.system import (
    UnitConversionError,
)


def test_meter_to_millimeter():

    result = unit_system.convert(
        value=1,
        quantity="length",
        from_unit="m",
        to_unit="mm",
    )

    assert result == 1000


def test_bar_to_pascal():

    result = unit_system.convert(
        value=1,
        quantity="pressure",
        from_unit="bar",
        to_unit="Pa",
    )

    assert result == 100000


def test_psi_to_pascal():

    result = unit_system.convert(
        value=1,
        quantity="pressure",
        from_unit="psi",
        to_unit="Pa",
    )

    assert abs(result - 6894.757293168) < 1e-9


def test_celsius_to_kelvin():

    result = unit_system.convert(
        value=0,
        quantity="temperature",
        from_unit="C",
        to_unit="K",
    )

    assert result == 273.15


def test_kelvin_to_celsius():

    result = unit_system.convert(
        value=273.15,
        quantity="temperature",
        from_unit="K",
        to_unit="C",
    )

    assert abs(result) < 1e-12


def test_kilometers_per_hour_to_meters_per_second():

    result = unit_system.convert(
        value=36,
        quantity="velocity",
        from_unit="km/h",
        to_unit="m/s",
    )

    assert result == 10


def test_cP_to_Pa_second():

    result = unit_system.convert(
        value=1,
        quantity="dynamic_viscosity",
        from_unit="cP",
        to_unit="Pa*s",
    )

    assert result == 0.001


def test_kWh_to_joule():

    result = unit_system.convert(
        value=1,
        quantity="energy",
        from_unit="kWh",
        to_unit="J",
    )

    assert result == 3.6e6


def test_invalid_quantity():

    with pytest.raises(UnitConversionError):

        unit_system.convert(
            value=1,
            quantity="not_a_quantity",
            from_unit="m",
            to_unit="mm",
        )


def test_invalid_unit():

    with pytest.raises(UnitConversionError):

        unit_system.convert(
            value=1,
            quantity="length",
            from_unit="m",
            to_unit="invalid",
        )
