
from backend.database.engine import (
    check_database_connection,
)


def database_is_ready():

    try:

        return bool(
            check_database_connection()
        )

    except Exception:

        return False
