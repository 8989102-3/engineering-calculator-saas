
from pathlib import Path
import uuid


from backend.auth.security import (
    hash_password,
)


from backend.auth.users import (
    UserRepository,
)


from backend.database.engine import (
    Base,
    engine,
)


from backend.database.history import (
    CalculationHistoryRepository,
)


from backend.database.models import (
    UserModel,
)


def test_database_tables_exist():

    Base.metadata.create_all(
        bind=engine
    )


    table_names = set(
        Base.metadata.tables.keys()
    )


    assert (
        "users"
        in
        table_names
    )


    assert (
        "calculation_history"
        in
        table_names
    )


def test_user_persistence():

    repository = (
        UserRepository()
    )


    email = (

        "persistent-"
        +
        str(uuid.uuid4())
        +
        "@example.com"

    )


    created = repository.create(

        email,

        hash_password(
            "persistent-password"
        ),

    )


    loaded = (
        repository.get_by_id(
            created.id
        )
    )


    assert loaded is not None

    assert (
        loaded.email
        ==
        email
    )


    assert (
        loaded.id
        ==
        created.id
    )


def test_user_usage_persistence():

    repository = (
        UserRepository()
    )


    email = (

        "usage-"
        +
        str(uuid.uuid4())
        +
        "@example.com"

    )


    user = repository.create(

        email,

        hash_password(
            "usage-password"
        ),

    )


    repository.increment_usage(
        user.id
    )


    loaded = (
        repository.get_by_id(
            user.id
        )
    )


    assert (
        loaded.monthly_calculations
        ==
        1
    )


def test_history_persistence():

    user_repository = (
        UserRepository()
    )


    history_repository = (
        CalculationHistoryRepository()
    )


    email = (

        "history-"
        +
        str(uuid.uuid4())
        +
        "@example.com"

    )


    user = user_repository.create(

        email,

        hash_password(
            "history-password"
        ),

    )


    created = (
        history_repository.create(

            user_id=user.id,

            calculator_id="reynolds-number",

            calculator_name="Reynolds Number",

            category="Fluid Mechanics",

            inputs={

                "density":
                    1000,

                "velocity":
                    2,

                "diameter":
                    0.1,

            },

            results={

                "reynolds_number":
                    200000,

            },

        )
    )


    assert (
        created["calculator_id"]
        ==
        "reynolds-number"
    )


    records = (
        history_repository.list_for_user(
            user.id
        )
    )


    assert len(
        records
    ) >= 1


    assert (
        records[0]["results"]
        ["reynolds_number"]
        ==
        200000
    )


def test_history_delete():

    user_repository = (
        UserRepository()
    )


    history_repository = (
        CalculationHistoryRepository()
    )


    email = (

        "delete-"
        +
        str(uuid.uuid4())
        +
        "@example.com"

    )


    user = user_repository.create(

        email,

        hash_password(
            "delete-password"
        ),

    )


    record = (
        history_repository.create(

            user_id=user.id,

            calculator_id="test-calculator",

            calculator_name="Test Calculator",

            category="Testing",

            inputs={

                "value":
                    1,

            },

            results={

                "result":
                    2,

            },

        )
    )


    assert (
        history_repository.delete_for_user(

            user.id,

            record["id"],

        )
    )


    records = (
        history_repository.list_for_user(
            user.id
        )
    )


    assert all(

        item["id"]
        !=
        record["id"]

        for item
        in records

    )
