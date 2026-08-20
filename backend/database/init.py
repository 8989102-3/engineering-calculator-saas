
from backend.database.engine import (
    engine,
)


def initialize_database():

    from backend.database.models import (
        Base,
    )

    Base.metadata.create_all(
        bind=engine
    )


    return True
