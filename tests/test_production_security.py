
from pathlib import Path


ROOT = Path(
    "/content/ENGINEERING_CALCULATOR_SAAS"
)


def test_production_config_exists():

    path = (
        ROOT
        /
        "backend"
        /
        "config.py"
    )

    assert path.exists()


def test_rate_limiter_exists():

    path = (
        ROOT
        /
        "backend"
        /
        "security.py"
    )

    assert path.exists()


def test_logging_configuration_exists():

    path = (
        ROOT
        /
        "backend"
        /
        "logging_config.py"
    )

    assert path.exists()


def test_health_api_exists():

    path = (
        ROOT
        /
        "backend"
        /
        "api"
        /
        "health.py"
    )

    assert path.exists()


def test_environment_configuration():

    code = (
        ROOT
        /
        "backend"
        /
        "config.py"
    ).read_text(
        encoding="utf-8"
    )

    assert (
        "os.getenv"
        in
        code
    )


def test_rate_limit_is_configurable():

    code = (
        ROOT
        /
        "backend"
        /
        "config.py"
    ).read_text(
        encoding="utf-8"
    )

    assert (
        "RATE_LIMIT_REQUESTS"
        in
        code
    )

    assert (
        "RATE_LIMIT_WINDOW_SECONDS"
        in
        code
    )


def test_no_secret_hardcoding():

    files = [

        ROOT
        /
        "backend"
        /
        "config.py",

        ROOT
        /
        "backend"
        /
        "security.py",

        ROOT
        /
        "backend"
        /
        "logging_config.py",

    ]

    forbidden = [

        "sk_live_",

        "sk_test_",

        "password=",

        "SECRET_KEY = \"",

    ]

    for path in files:

        code = path.read_text(
            encoding="utf-8"
        )

        for value in forbidden:

            assert value not in code


def test_rate_limiter_behavior():

    from backend.security import (
        InMemoryRateLimiter,
    )

    limiter = (
        InMemoryRateLimiter(
            limit=2,
            window_seconds=60,
        )
    )

    assert limiter.allow(
        "test-client"
    )

    assert limiter.allow(
        "test-client"
    )

    assert not limiter.allow(
        "test-client"
    )


def test_health_routes_defined():

    code = (
        ROOT
        /
        "backend"
        /
        "api"
        /
        "health.py"
    ).read_text(
        encoding="utf-8"
    )

    assert (
        "/health"
        in
        code
    )

    assert (
        "/ready"
        in
        code
    )
