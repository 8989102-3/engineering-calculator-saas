
import os


def validate_production_environment():

    errors = []


    environment = os.getenv(
        "APP_ENV",
        "development",
    )


    if environment != "production":

        return {
            "valid":
                True,

            "environment":
                environment,

            "errors":
                [],
        }


    jwt_secret = os.getenv(
        "JWT_SECRET_KEY",
        "",
    )


    if (
        not jwt_secret
        or
        jwt_secret == "CHANGE_ME"
    ):

        errors.append(
            "JWT_SECRET_KEY must be configured."
        )


    database_url = os.getenv(
        "DATABASE_URL",
        "",
    )


    if not database_url:

        errors.append(
            "DATABASE_URL must be configured."
        )


    return {

        "valid":
            len(errors) == 0,

        "environment":
            environment,

        "errors":
            errors,

    }
