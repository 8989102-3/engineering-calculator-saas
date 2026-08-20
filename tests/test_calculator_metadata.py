
from fastapi.testclient import (
    TestClient,
)


from backend.api.app import (
    app,
)


from backend.calculator_metadata import (
    get_or_generate_metadata,
)


from backend.calculator_registry import (
    registry,
)


client = TestClient(
    app
)


# ============================================================
# METADATA DIRECT ACCESS
# ============================================================

def test_reynolds_metadata():

    calculator = registry.get(
        "reynolds-number"
    )


    metadata = (
        get_or_generate_metadata(

            "reynolds-number",

            calculator,

        )
    )


    assert (
        "inputs"
        in
        metadata
    )


    assert (
        "density"
        in
        metadata["inputs"]
    )


    density = (
        metadata["inputs"]
        ["density"]
    )


    assert (
        density["default_unit"]
        ==
        "kg/m^3"
    )


    assert (
        "kg/m^3"
        in
        density["units"]
    )


# ============================================================
# METADATA API
# ============================================================

def test_metadata_endpoint():

    response = client.get(

        "/api/calculators/"
        "reynolds-number/"
        "metadata"

    )


    assert (
        response.status_code
        ==
        200
    )


    data = response.json()


    assert (
        data["calculator"]["id"]
        ==
        "reynolds-number"
    )


    assert (
        "inputs"
        in
        data["metadata"]
    )


# ============================================================
# METADATA IN CALCULATOR LIST
# ============================================================

def test_metadata_in_calculator_list():

    response = client.get(
        "/api/calculators"
    )


    assert (
        response.status_code
        ==
        200
    )


    data = response.json()


    reynolds = next(

        item

        for item
        in data["calculators"]

        if item["id"]
        ==
        "reynolds-number"

    )


    assert (
        "metadata"
        in
        reynolds
    )


# ============================================================
# GENERIC METADATA FALLBACK
# ============================================================

def test_generic_metadata_fallback():

    calculator = registry.get(
        "isothermal-process"
    )


    metadata = (
        get_or_generate_metadata(

            "isothermal-process",

            calculator,

        )
    )


    assert (
        "inputs"
        in
        metadata
    )


    assert (
        len(
            metadata["inputs"]
        )
        >
        0
    )
