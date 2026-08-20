
"""
Persistent user repository.

The public interface intentionally resembles the previous
in-memory repository so the authentication API remains stable.
"""


from dataclasses import (
    dataclass,
)


from backend.database.engine import (
    SessionLocal,
)


from backend.database.init import (
    initialize_database,
)


from backend.database.models import (
    UserModel,
)


# Ensure the database exists when authentication starts.
initialize_database()


@dataclass
class User:

    id: int

    email: str

    password_hash: str

    is_premium: bool = False

    monthly_calculations: int = 0


def _to_user(
    model: UserModel,
):

    return User(

        id=model.id,

        email=model.email,

        password_hash=model.password_hash,

        is_premium=model.is_premium,

        monthly_calculations=model.monthly_calculations,

    )


class UserRepository:

    def create(
        self,
        email: str,
        password_hash: str,
    ):

        normalized_email = (
            email.strip().lower()
        )


        with SessionLocal() as db:

            existing = (

                db.query(
                    UserModel
                )

                .filter(
                    UserModel.email
                    ==
                    normalized_email
                )

                .first()

            )


            if existing is not None:

                raise ValueError(
                    "Email already registered."
                )


            model = UserModel(

                email=normalized_email,

                password_hash=password_hash,

                is_premium=False,

                monthly_calculations=0,

            )


            db.add(
                model
            )


            db.commit()

            db.refresh(
                model
            )


            return _to_user(
                model
            )


    def get_by_email(
        self,
        email: str,
    ):

        normalized_email = (
            email.strip().lower()
        )


        with SessionLocal() as db:

            model = (

                db.query(
                    UserModel
                )

                .filter(
                    UserModel.email
                    ==
                    normalized_email
                )

                .first()

            )


            if model is None:

                return None


            return _to_user(
                model
            )


    def get_by_id(
        self,
        user_id: int,
    ):

        with SessionLocal() as db:

            model = (

                db.query(
                    UserModel
                )

                .filter(
                    UserModel.id
                    ==
                    user_id
                )

                .first()

            )


            if model is None:

                return None


            return _to_user(
                model
            )


    def increment_usage(
        self,
        user_id: int,
    ):

        with SessionLocal() as db:

            model = (

                db.query(
                    UserModel
                )

                .filter(
                    UserModel.id
                    ==
                    user_id
                )

                .first()

            )


            if model is None:

                raise ValueError(
                    "User not found."
                )


            model.monthly_calculations += 1


            db.commit()


            return (
                model.monthly_calculations
            )


    def set_premium(
        self,
        user_id: int,
        value: bool,
    ):

        with SessionLocal() as db:

            model = (

                db.query(
                    UserModel
                )

                .filter(
                    UserModel.id
                    ==
                    user_id
                )

                .first()

            )


            if model is None:

                raise ValueError(
                    "User not found."
                )


            model.is_premium = bool(
                value
            )


            db.commit()


            return _to_user(
                model
            )


    def reset_usage(self):

        with SessionLocal() as db:

            models = (
                db.query(
                    UserModel
                )
                .all()
            )


            for model in models:

                model.monthly_calculations = 0


            db.commit()


user_repository = (
    UserRepository()
)
