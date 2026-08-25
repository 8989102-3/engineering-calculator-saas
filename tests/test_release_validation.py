
from pathlib import Path

from fastapi.testclient import TestClient

from backend.api.app import app


ROOT = Path(
    "/content/ENGINEERING_CALCULATOR_SAAS"
)


client = TestClient(app)


# ============================================================
# HEALTH
# ============================================================

def test_health_endpoint():

    response = client.get(
        "/api/health"
    )

    assert response.status_code == 200


def test_readiness_endpoint():

    response = client.get(
        "/api/ready"
    )

    assert response.status_code in {
        200,
        503,
    }


# ============================================================
# PRICING
# ============================================================

def test_pricing_endpoint():

    response = client.get(
        "/api/billing/plans"
    )

    assert response.status_code == 200

    data = response.json()

    assert "plans" in data


# ============================================================
# CALCULATOR DISCOVERY
# ============================================================

def test_calculator_list_endpoint():

    response = client.get(
        "/api/calculators"
    )

    assert response.status_code == 200


# ============================================================
# UNKNOWN CALCULATOR
# ============================================================

def test_unknown_calculator():

    response = client.post(

        "/api/calculators/"
        "does-not-exist/calculate",

        json={
            "inputs": {}
        },

    )

    assert response.status_code == 404


# ============================================================
# AUTHENTICATION
# ============================================================

def test_registration_validation():

    response = client.post(

        "/api/auth/register",

        json={

            "email":
                "invalid-email",

            "password":
                "short",

        },

    )

    assert response.status_code in {
        400,
        422,
    }


def test_login_validation():

    response = client.post(

        "/api/auth/login",

        json={

            "email":
                "nonexistent@example.com",

            "password":
                "incorrect-password",

        },

    )

    assert response.status_code in {
        401,
        404,
        422,
    }


# ============================================================
# AUTHENTICATED ENDPOINT PROTECTION
# ============================================================

def test_current_user_requires_authentication():

    response = client.get(
        "/api/auth/me"
    )

    assert response.status_code == 401


def test_usage_requires_authentication():

    response = client.get(
        "/api/auth/usage"
    )

    assert response.status_code == 401


def test_history_requires_authentication():

    response = client.get(
        "/api/history"
    )

    assert response.status_code == 401


def test_billing_status_requires_authentication():

    response = client.get(
        "/api/billing/status"
    )

    assert response.status_code == 401


# ============================================================
# CHECKOUT PROTECTION
# ============================================================

def test_checkout_requires_authentication():

    response = client.post(
        "/api/billing/checkout"
    )

    assert response.status_code == 401


# ============================================================
# WEBHOOK BOUNDARY
# ============================================================

def test_webhook_endpoint_exists():

    response = client.post(

        "/api/billing/webhook",

        content=b"invalid",

        headers={

            "stripe-signature":
                "invalid",

        },

    )


    # The webhook boundary is allowed to respond with:
    #
    # 400 -> invalid webhook/signature
    #
    # 200 -> Stripe integration is not configured
    #        and the endpoint safely acknowledges receipt
    #
    assert response.status_code in {
        200,
        400,
        422,
    }


    # If the endpoint gracefully reports that Stripe
    # is not configured, verify that response contract.

    if response.status_code == 200:

        data = response.json()

        assert (
            "received"
            in
            data
        )


# ============================================================
# FRONTEND
# ============================================================

def test_frontend_files_exist():

    required = [

        ROOT
        /
        "frontend"
        /
        "index.html",

        ROOT
        /
        "frontend"
        /
        "app.js",

        ROOT
        /
        "frontend"
        /
        "server.py",

    ]

    active_css = [
        "regalia.css",
        "regalia-layout.css",
        "regalia-premium.css",
        "regalia-calculator.css",
        "regalia-inputs.css",
        "regalia-results.css",
        "regalia-history-pricing.css",
        "regalia-auth.css",
        "regalia-hero.css",
        "regalia-ux.css",
    ]

    required.extend(
        [
            ROOT
            /
            "frontend"
            /
            "css"
            /
            filename
            for filename in active_css
        ]
    )

    for path in required:
        assert path.exists()


def test_production_configuration_exists():

    required = [

        ROOT
        /
        "Dockerfile",

        ROOT
        /
        "docker-compose.yml",

        ROOT
        /
        ".env.example",

        ROOT
        /
        ".gitignore",

    ]


    for path in required:

        assert path.exists()


# ============================================================
# DATABASE
# ============================================================

def test_database_configuration_exists():

    required = [

        ROOT
        /
        "backend"
        /
        "database"
        /
        "config.py",

        ROOT
        /
        "backend"
        /
        "database"
        /
        "engine.py",

        ROOT
        /
        "backend"
        /
        "database"
        /
        "models.py",

        ROOT
        /
        "backend"
        /
        "database"
        /
        "history.py",

    ]


    for path in required:

        assert path.exists()


# ============================================================
# SECURITY
# ============================================================

def test_security_modules_exist():

    required = [

        ROOT
        /
        "backend"
        /
        "security.py",

        ROOT
        /
        "backend"
        /
        "production_validation.py",

        ROOT
        /
        "backend"
        /
        "auth"
        /
        "security.py",

    ]


    for path in required:

        assert path.exists()
