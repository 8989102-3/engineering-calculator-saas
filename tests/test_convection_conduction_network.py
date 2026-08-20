
from backend.calculators.heat_transfer.convection_resistance import (
    calculate_convection_resistance,
)

from backend.calculators.heat_transfer.convection_conduction_network import (
    ConvectionConductionNetworkCalculator,
)


# ============================================================
# CONVECTION RESISTANCE
# ============================================================

def test_convection_resistance():

    result = calculate_convection_resistance(
        heat_transfer_coefficient=100,
        area=2,
    )

    expected = 1 / (100 * 2)

    assert abs(
        result - expected
    ) < 1e-12


# ============================================================
# SINGLE CONDUCTION LAYER
# ============================================================

def test_single_layer_network():

    calculator = (
        ConvectionConductionNetworkCalculator()
    )


    result = calculator.calculate(

        h_hot=100,

        h_cold=50,

        area=2,

        temperature_hot_fluid=100,

        temperature_cold_fluid=20,

        layers=[
            {
                "thickness": 0.1,
                "thermal_conductivity": 10,
            }
        ],

    )


    r_hot = (
        1 / (100 * 2)
    )


    r_wall = (
        0.1 / (10 * 2)
    )


    r_cold = (
        1 / (50 * 2)
    )


    expected_total = (
        r_hot
        + r_wall
        + r_cold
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
# TWO CONDUCTION LAYERS
# ============================================================

def test_two_layer_network():

    calculator = (
        ConvectionConductionNetworkCalculator()
    )


    result = calculator.calculate(

        h_hot=100,

        h_cold=25,

        area=2,

        temperature_hot_fluid=120,

        temperature_cold_fluid=20,

        layers=[

            {
                "thickness": 0.05,
                "thermal_conductivity": 10,
            },

            {
                "thickness": 0.10,
                "thermal_conductivity": 0.5,
            },

        ],

    )


    r_hot = (
        1 / (100 * 2)
    )


    r_1 = (
        0.05 / (10 * 2)
    )


    r_2 = (
        0.10 / (0.5 * 2)
    )


    r_cold = (
        1 / (25 * 2)
    )


    expected_total = (
        r_hot
        + r_1
        + r_2
        + r_cold
    )


    expected_heat_rate = (
        100 / expected_total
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
# TEMPERATURE DROP CHECK
# ============================================================

def test_temperature_profile():

    calculator = (
        ConvectionConductionNetworkCalculator()
    )


    result = calculator.calculate(

        h_hot=100,

        h_cold=100,

        area=1,

        temperature_hot_fluid=100,

        temperature_cold_fluid=0,

        layers=[
            {
                "thickness": 0.1,
                "thermal_conductivity": 1,
            }
        ],

    )


    hot_surface = (
        result["hot_surface_temperature"]
    )


    cold_surface = (
        result["cold_surface_temperature"]
    )


    assert (
        100
        > hot_surface
        > cold_surface
        > 0
    )


    assert abs(
        hot_surface
        - (
            100
            - result["heat_rate_si"]
            * result[
                "hot_convection_resistance"
            ]
        )
    ) < 1e-12


# ============================================================
# ENGINEERING UNITS
# ============================================================

def test_network_units():

    calculator = (
        ConvectionConductionNetworkCalculator()
    )


    result = calculator.calculate(

        h_hot=100,

        h_cold=50,

        area=20000,

        temperature_hot_fluid=100,

        temperature_cold_fluid=20,

        layers=[
            {
                "thickness": 100,
                "thermal_conductivity": 10,
            }
        ],

        area_unit="cm^2",

        thickness_unit="mm",

        heat_rate_output_unit="kW",

    )


    # Area = 2 m²
    #
    # R_hot = 1/(100*2) = 0.005
    #
    # R_wall = 0.1/(10*2) = 0.005
    #
    # R_cold = 1/(50*2) = 0.01
    #
    # R_total = 0.02 K/W
    #
    # Q = 80/0.02 = 4000 W = 4 kW

    expected = 4.0


    assert abs(
        result["heat_rate"]
        - expected
    ) < 1e-12


# ============================================================
# INVALID COEFFICIENT
# ============================================================

def test_invalid_h():

    calculator = (
        ConvectionConductionNetworkCalculator()
    )


    try:

        calculator.calculate(

            h_hot=0,

            h_cold=50,

            area=1,

            temperature_hot_fluid=100,

            temperature_cold_fluid=20,

            layers=[
                {
                    "thickness": 0.1,
                    "thermal_conductivity": 10,
                }
            ],

        )

    except ValueError:

        return


    raise AssertionError(
        "Zero heat-transfer coefficient "
        "should raise ValueError."
    )
