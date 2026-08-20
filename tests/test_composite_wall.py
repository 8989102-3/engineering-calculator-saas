
from backend.calculators.heat_transfer.composite_wall import (
    CompositeWallCalculator,
)


# ============================================================
# SINGLE LAYER
# ============================================================

def test_single_layer_matches_plane_wall():

    calculator = CompositeWallCalculator()

    result = calculator.calculate(

        layers=[
            {
                "thickness": 0.1,
                "thermal_conductivity": 10,
            }
        ],

        area=2,

        temperature_hot=100,

        temperature_cold=20,

    )


    expected_resistance = (
        0.1
        / (10 * 2)
    )


    expected_heat_rate = (
        (100 - 20)
        / expected_resistance
    )


    assert abs(
        result["total_resistance"]
        - expected_resistance
    ) < 1e-12


    assert abs(
        result["heat_rate_si"]
        - expected_heat_rate
    ) < 1e-12


# ============================================================
# TWO LAYERS
# ============================================================

def test_two_layer_wall():

    calculator = CompositeWallCalculator()


    result = calculator.calculate(

        layers=[

            {
                "thickness": 0.1,
                "thermal_conductivity": 10,
            },

            {
                "thickness": 0.2,
                "thermal_conductivity": 0.5,
            },

        ],

        area=2,

        temperature_hot=100,

        temperature_cold=20,

    )


    resistance_1 = (
        0.1
        / (10 * 2)
    )


    resistance_2 = (
        0.2
        / (0.5 * 2)
    )


    expected_total = (
        resistance_1
        + resistance_2
    )


    expected_heat_rate = (
        (100 - 20)
        / expected_total
    )


    assert abs(
        result["total_resistance"]
        - expected_total
    ) < 1e-12


    assert abs(
        result["heat_rate_si"]
        - expected_heat_rate
    ) < 1e-12


# ============================================================
# INTERFACE TEMPERATURE
# ============================================================

def test_interface_temperature():

    calculator = CompositeWallCalculator()


    result = calculator.calculate(

        layers=[

            {
                "thickness": 0.1,
                "thermal_conductivity": 10,
            },

            {
                "thickness": 0.2,
                "thermal_conductivity": 0.5,
            },

        ],

        area=2,

        temperature_hot=100,

        temperature_cold=20,

    )


    interface_temperature = (
        result["interface_temperatures"][0]
    )


    resistance_1 = (
        0.1
        / (10 * 2)
    )


    expected_temperature = (
        100
        - result["heat_rate_si"]
        * resistance_1
    )


    assert abs(
        interface_temperature
        - expected_temperature
    ) < 1e-12


# ============================================================
# ENGINEERING UNITS
# ============================================================

def test_composite_wall_units():

    calculator = CompositeWallCalculator()


    result = calculator.calculate(

        layers=[

            {
                "thickness": 100,
                "thermal_conductivity": 10,
            },

            {
                "thickness": 200,
                "thermal_conductivity": 0.5,
            },

        ],

        area=20000,

        temperature_hot=100,

        temperature_cold=20,

        area_unit="cm^2",

        thickness_unit="mm",

        heat_rate_output_unit="kW",

    )


    # Same physical problem as the
    # two-layer SI test above.
    #
    # Area = 20000 cm² = 2 m²
    # Layer 1 = 100 mm = 0.1 m
    # Layer 2 = 200 mm = 0.2 m
    #
    # Expected heat rate:
    #
    # R1 = 0.1/(10*2) = 0.005 K/W
    # R2 = 0.2/(0.5*2) = 0.2 K/W
    #
    # Rtotal = 0.205 K/W
    #
    # Q = 80/0.205 = 390.2439 W
    #   = 0.3902439 kW

    expected = (
        80
        / 0.205
        / 1000
    )


    assert abs(
        result["heat_rate"]
        - expected
    ) < 1e-10


# ============================================================
# EMPTY LAYER LIST
# ============================================================

def test_empty_layers():

    calculator = CompositeWallCalculator()


    try:

        calculator.calculate(

            layers=[],

            area=1,

            temperature_hot=100,

            temperature_cold=20,

        )

    except ValueError:

        return


    raise AssertionError(
        "Empty layer list should raise ValueError."
    )


# ============================================================
# INVALID LAYER
# ============================================================

def test_invalid_layer():

    calculator = CompositeWallCalculator()


    try:

        calculator.calculate(

            layers=[
                {
                    "thickness": 0,
                    "thermal_conductivity": 10,
                }
            ],

            area=1,

            temperature_hot=100,

            temperature_cold=20,

        )

    except ValueError:

        return


    raise AssertionError(
        "Invalid layer thickness should "
        "raise ValueError."
    )
