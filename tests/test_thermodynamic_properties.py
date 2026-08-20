
from backend.calculators.thermodynamics.properties import (
    EnthalpyChangeCalculator,
    SpecificEnthalpyChangeCalculator,
    SpecificHeatRelationCalculator,
    GammaCalculator,
)


# ============================================================
# ENTHALPY
# ============================================================

def test_enthalpy_change():

    calculator = (
        EnthalpyChangeCalculator()
    )


    result = calculator.calculate(

        mass=2,

        specific_heat_cp=1000,

        temperature_initial=300,

        temperature_final=400,

    )


    assert abs(
        result["enthalpy_change_si"]
        - 200000
    ) < 1e-12


# ============================================================
# ENTHALPY kJ
# ============================================================

def test_enthalpy_change_kj():

    calculator = (
        EnthalpyChangeCalculator()
    )


    result = calculator.calculate(

        mass=2,

        specific_heat_cp=1000,

        temperature_initial=300,

        temperature_final=400,

        energy_output_unit="kJ",

    )


    assert abs(
        result["enthalpy_change"]
        - 200
    ) < 1e-12


# ============================================================
# ENTHALPY WITH CELSIUS
# ============================================================

def test_enthalpy_temperature_units():

    calculator = (
        EnthalpyChangeCalculator()
    )


    result = calculator.calculate(

        mass=1,

        specific_heat_cp=1000,

        temperature_initial=20,

        temperature_final=120,

        temperature_unit="C",

        energy_output_unit="kJ",

    )


    assert abs(
        result["enthalpy_change"]
        - 100
    ) < 1e-12


# ============================================================
# SPECIFIC ENTHALPY
# ============================================================

def test_specific_enthalpy():

    calculator = (
        SpecificEnthalpyChangeCalculator()
    )


    result = calculator.calculate(

        specific_heat_cp=1005,

        temperature_initial=300,

        temperature_final=500,

    )


    assert abs(
        result["specific_enthalpy_change_si"]
        - 201000
    ) < 1e-12


# ============================================================
# SPECIFIC HEAT RELATION — cp/cv
# ============================================================

def test_specific_heat_cp_cv():

    calculator = (
        SpecificHeatRelationCalculator()
    )


    result = calculator.calculate(

        gas_constant=287.05,

        cp=1004.75,

        cv=717.70,

    )


    expected_gamma = (
        1004.75
        / 717.70
    )


    assert abs(
        result["gamma"]
        - expected_gamma
    ) < 1e-12


# ============================================================
# SPECIFIC HEAT RELATION — cp/gamma
# ============================================================

def test_specific_heat_cp_gamma():

    calculator = (
        SpecificHeatRelationCalculator()
    )


    cp = 1004.75

    gamma = 1.4

    cv = (
        cp / gamma
    )

    gas_constant = (
        cp - cv
    )


    result = calculator.calculate(

        gas_constant=gas_constant,

        cp=cp,

        gamma=gamma,

    )


    assert abs(
        result["cv"]
        - cv
    ) < 1e-12


# ============================================================
# SPECIFIC HEAT RELATION — cv/gamma
# ============================================================

def test_specific_heat_cv_gamma():

    calculator = (
        SpecificHeatRelationCalculator()
    )


    cv = 718.0

    gamma = 1.4

    cp = (
        gamma * cv
    )

    gas_constant = (
        cp - cv
    )


    result = calculator.calculate(

        gas_constant=gas_constant,

        cv=cv,

        gamma=gamma,

    )


    assert abs(
        result["cp"]
        - cp
    ) < 1e-12


# ============================================================
# GAMMA
# ============================================================

def test_gamma():

    calculator = (
        GammaCalculator()
    )


    result = calculator.calculate(

        cp=1004.75,

        cv=717.6785714285714,

    )


    assert abs(
        result["gamma"]
        - 1.4
    ) < 1e-12


# ============================================================
# INVALID CP
# ============================================================

def test_invalid_cp():

    calculator = (
        EnthalpyChangeCalculator()
    )


    try:

        calculator.calculate(

            mass=1,

            specific_heat_cp=0,

            temperature_initial=300,

            temperature_final=400,

        )

    except ValueError:

        return


    raise AssertionError(
        "Non-positive cp should fail."
    )


# ============================================================
# INVALID GAMMA
# ============================================================

def test_invalid_gamma():

    calculator = (
        GammaCalculator()
    )


    try:

        calculator.calculate(

            cp=700,

            cv=800,

        )

    except ValueError:

        return


    raise AssertionError(
        "cp <= cv should fail."
    )
