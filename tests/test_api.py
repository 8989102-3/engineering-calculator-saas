
from fastapi.testclient import (
    TestClient,
)


from backend.api.app import (
    app,
)


client = TestClient(
    app
)


# ============================================================
# HEALTH
# ============================================================

def test_health():

    response = client.get(
        "/api/health"
    )


    assert (
        response.status_code
        ==
        200
    )


    data = response.json()


    assert (
        data["status"]
        ==
        "ok"
    )


# ============================================================
# CALCULATOR LIST
# ============================================================

def test_calculator_list():

    response = client.get(
        "/api/calculators"
    )


    assert (
        response.status_code
        ==
        200
    )


    data = response.json()


    assert (
        data["count"]
        >=
        40
    )


    ids = [

        item["id"]

        for item
        in data["calculators"]

    ]


    assert (
        "reynolds-number"
        in ids
    )


    assert (
        "otto-cycle"
        in ids
    )


# ============================================================
# SINGLE CALCULATOR
# ============================================================

def test_get_calculator():

    response = client.get(

        "/api/calculators/"
        "reynolds-number"

    )


    assert (
        response.status_code
        ==
        200
    )


    data = response.json()


    assert (
        data["id"]
        ==
        "reynolds-number"
    )


# ============================================================
# UNKNOWN CALCULATOR
# ============================================================

def test_unknown_calculator():

    response = client.get(

        "/api/calculators/"
        "does-not-exist"

    )


    assert (
        response.status_code
        ==
        404
    )


    data = response.json()


    assert (
        "not found"
        in
        data["detail"].lower()
    )


# ============================================================
# REYNOLDS API
# ============================================================

def test_reynolds_api():

    response = client.post(

        "/api/calculators/"
        "reynolds-number/calculate",

        json={

            "inputs": {

                "density":
                    1000.0,

                "velocity":
                    2.0,

                "diameter":
                    0.1,

                "dynamic_viscosity":
                    0.001,

            }

        },

    )


    assert (
        response.status_code
        ==
        200
    )


    data = response.json()


    assert (
        abs(

            data[
                "results"
            ][
                "reynolds_number"
            ]

            -

            200000.0

        )

        <

        1e-9

    )


# ============================================================
# REYNOLDS API WITH ENGINEERING UNITS
#
# Inputs:
#
#     density = 1 g/cm^3
#     velocity = 7.2 km/h
#     diameter = 100 mm
#     viscosity = 1 mPa*s
#
# SI conversion:
#
#     1 g/cm^3 = 1000 kg/m^3
#     7.2 km/h  = 2 m/s
#     100 mm    = 0.1 m
#     1 mPa*s   = 0.001 Pa*s
#
# Therefore:
#
#     Re =
#     (1000)(2)(0.1)/(0.001)
#
#     Re = 200000
# ============================================================

def test_reynolds_api_units():

    response = client.post(

        "/api/calculators/"
        "reynolds-number/calculate",

        json={

            "inputs": {

                "density":
                    1.0,

                "velocity":
                    7.2,

                "diameter":
                    100.0,

                "dynamic_viscosity":
                    1.0,

                "density_unit":
                    "g/cm^3",

                "velocity_unit":
                    "km/h",

                "diameter_unit":
                    "mm",

                "dynamic_viscosity_unit":
                    "mPa*s",

            }

        },

    )


    assert (
        response.status_code
        ==
        200
    )


    data = response.json()


    assert (
        abs(

            data[
                "results"
            ][
                "reynolds_number"
            ]

            -

            200000.0

        )

        <

        1e-9

    )


# ============================================================
# INVALID REYNOLDS INPUT
# ============================================================

def test_invalid_calculator_input():

    response = client.post(

        "/api/calculators/"
        "reynolds-number/calculate",

        json={

            "inputs": {

                "density":
                    -1000.0,

                "velocity":
                    2.0,

                "diameter":
                    0.1,

                "dynamic_viscosity":
                    0.001,

            }

        },

    )


    assert (
        response.status_code
        ==
        422
    )


# ============================================================
# UNKNOWN CALCULATOR EXECUTION
# ============================================================

def test_unknown_calculator_execution():

    response = client.post(

        "/api/calculators/"
        "does-not-exist/calculate",

        json={

            "inputs": {}

        },

    )


    assert (
        response.status_code
        ==
        404
    )


    data = response.json()


    assert (
        "not found"
        in
        data["detail"].lower()
    )
