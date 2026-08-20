
from pathlib import Path


ROOT = Path(
    "/content/ENGINEERING_CALCULATOR_SAAS"
)


FRONTEND = (
    ROOT
    /
    "frontend"
)


def test_frontend_files_exist():

    assert (
        (
            FRONTEND
            /
            "index.html"
        ).exists()
    )


    assert (
        (
            FRONTEND
            /
            "styles.css"
        ).exists()
    )


    assert (
        (
            FRONTEND
            /
            "app.js"
        ).exists()
    )


def test_authentication_ui_exists():

    html = (
        FRONTEND
        /
        "index.html"
    ).read_text(
        encoding="utf-8"
    )


    assert (
        'id="login-form"'
        in
        html
    )


    assert (
        'id="register-form"'
        in
        html
    )


    assert (
        'id="logout-button"'
        in
        html
    )


def test_history_ui_exists():

    html = (
        FRONTEND
        /
        "index.html"
    ).read_text(
        encoding="utf-8"
    )


    assert (
        'id="history-section"'
        in
        html
    )


    assert (
        'id="history-list"'
        in
        html
    )


    assert (
        'id="clear-history-button"'
        in
        html
    )


def test_frontend_auth_logic_exists():

    javascript = (
        FRONTEND
        /
        "app.js"
    ).read_text(
        encoding="utf-8"
    )


    required_fragments = [

        "/api/auth/login",

        "/api/auth/register",

        "/api/auth/me",

        "/api/history",

        "localStorage",

        "saveToken",

        "clearToken",

        "loadHistory",

        "deleteHistory",

        "clearHistory",

    ]


    for fragment in (
        required_fragments
    ):

        assert (
            fragment
            in
            javascript
        )


def test_usage_ui_exists():

    html = (
        FRONTEND
        /
        "index.html"
    ).read_text(
        encoding="utf-8"
    )


    assert (
        'id="usage-display"'
        in
        html
    )


def test_responsive_css_exists():

    css = (
        FRONTEND
        /
        "styles.css"
    ).read_text(
        encoding="utf-8"
    )


    assert (
        "@media"
        in
        css
    )
