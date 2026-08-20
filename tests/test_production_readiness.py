
from pathlib import Path


ROOT = Path(
    "/content/ENGINEERING_CALCULATOR_SAAS"
)


def test_database_config_exists():

    assert (
        ROOT
        /
        "backend"
        /
        "database"
        /
        "config.py"
    ).exists()


def test_database_engine_exists():

    assert (
        ROOT
        /
        "backend"
        /
        "database"
        /
        "engine.py"
    ).exists()


def test_database_health_exists():

    assert (
        ROOT
        /
        "backend"
        /
        "database"
        /
        "health.py"
    ).exists()


def test_stripe_event_processor_exists():

    assert (
        ROOT
        /
        "backend"
        /
        "stripe_events.py"
    ).exists()


def test_production_validation_exists():

    assert (
        ROOT
        /
        "backend"
        /
        "production_validation.py"
    ).exists()


def test_quota_service_exists():

    assert (
        ROOT
        /
        "backend"
        /
        "auth"
        /
        "quota.py"
    ).exists()


def test_database_configuration_is_environment_based():

    code = (
        ROOT
        /
        "backend"
        /
        "database"
        /
        "config.py"
    ).read_text(
        encoding="utf-8"
    )


    assert (
        "DATABASE_URL"
        in
        code
    )


    assert (
        "os.getenv"
        in
        code
    )


def test_production_validation_checks_jwt():

    code = (
        ROOT
        /
        "backend"
        /
        "production_validation.py"
    ).read_text(
        encoding="utf-8"
    )


    assert (
        "JWT_SECRET_KEY"
        in
        code
    )


def test_stripe_event_types_are_supported():

    code = (
        ROOT
        /
        "backend"
        /
        "stripe_events.py"
    ).read_text(
        encoding="utf-8"
    )


    assert (
        "checkout.session.completed"
        in
        code
    )


    assert (
        "customer.subscription.updated"
        in
        code
    )


    assert (
        "customer.subscription.deleted"
        in
        code
    )


def test_quota_service_has_premium_logic():

    code = (
        ROOT
        /
        "backend"
        /
        "auth"
        /
        "quota.py"
    ).read_text(
        encoding="utf-8"
    )


    assert (
        "get_plan_limit"
        in
        code
    )


    assert (
        "can_calculate"
        in
        code
    )


def test_subscription_service_has_lifecycle():

    code = (
        ROOT
        /
        "backend"
        /
        "auth"
        /
        "subscription_service.py"
    ).read_text(
        encoding="utf-8"
    )


    assert (
        "activate_subscription"
        in
        code
    )


    assert (
        "update_subscription"
        in
        code
    )


    assert (
        "cancel_subscription"
        in
        code
    )


    assert (
        "expire_subscription"
        in
        code
    )
