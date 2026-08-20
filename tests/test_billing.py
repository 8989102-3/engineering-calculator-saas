
from pathlib import Path


ROOT = Path(
    "/content/ENGINEERING_CALCULATOR_SAAS"
)


def test_subscription_configuration_exists():

    path = (
        ROOT
        /
        "backend"
        /
        "auth"
        /
        "subscription.py"
    )


    assert path.exists()


def test_subscription_service_exists():

    path = (
        ROOT
        /
        "backend"
        /
        "auth"
        /
        "subscription_service.py"
    )


    assert path.exists()


def test_payment_boundary_exists():

    path = (
        ROOT
        /
        "backend"
        /
        "payments.py"
    )


    assert path.exists()


def test_billing_api_exists():

    path = (
        ROOT
        /
        "backend"
        /
        "api"
        /
        "billing.py"
    )


    assert path.exists()


def test_billing_api_defines_routes():

    code = (
        ROOT
        /
        "backend"
        /
        "api"
        /
        "billing.py"
    ).read_text(
        encoding="utf-8"
    )


    assert (
        "/plans"
        in
        code
    )


    assert (
        "/checkout"
        in
        code
    )


    assert (
        "/status"
        in
        code
    )


    assert (
        "/webhook"
        in
        code
    )


def test_stripe_secret_is_environment_based():

    code = (
        ROOT
        /
        "backend"
        /
        "auth"
        /
        "subscription.py"
    ).read_text(
        encoding="utf-8"
    )


    assert (
        "os.getenv"
        in
        code
    )


    assert (
        "STRIPE_SECRET_KEY"
        in
        code
    )


def test_pricing_ui_exists():

    html = (
        ROOT
        /
        "frontend"
        /
        "index.html"
    ).read_text(
        encoding="utf-8"
    )


    assert (
        "pricing-section"
        in
        html
    )


    assert (
        "upgrade-button"
        in
        html
    )


def test_billing_frontend_exists():

    javascript = (
        ROOT
        /
        "frontend"
        /
        "app.js"
    ).read_text(
        encoding="utf-8"
    )


    assert (
        "/api/billing/plans"
        in
        javascript
    )


    assert (
        "/api/billing/checkout"
        in
        javascript
    )


def test_no_stripe_secret_hardcoded():

    files = [

        ROOT
        /
        "backend"
        /
        "payments.py",

        ROOT
        /
        "backend"
        /
        "api"
        /
        "billing.py",

    ]


    for path in files:

        code = path.read_text(
            encoding="utf-8"
        )


        assert (
            "sk_live_"
            not
            in
            code
        )


        assert (
            "sk_test_"
            not
            in
            code
        )
