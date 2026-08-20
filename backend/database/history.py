
"""
Calculation-history persistence.
"""


import json


from backend.database.engine import (
    SessionLocal,
)


from backend.database.models import (
    CalculationHistoryModel,
)


class CalculationHistoryRepository:

    def create(

        self,

        user_id: int,

        calculator_id: str,

        calculator_name: str,

        category: str,

        inputs: dict,

        results: dict,

    ):

        record = CalculationHistoryModel(

            user_id=user_id,

            calculator_id=calculator_id,

            calculator_name=calculator_name,

            category=category,

            inputs_json=json.dumps(
                inputs,
                sort_keys=True,
            ),

            results_json=json.dumps(
                results,
                sort_keys=True,
            ),

        )


        with SessionLocal() as db:

            db.add(
                record
            )

            db.commit()

            db.refresh(
                record
            )


            return self._serialize(
                record
            )


    def list_for_user(

        self,

        user_id: int,

        limit: int = 50,

    ):

        limit = max(
            1,
            min(
                int(limit),
                200,
            ),
        )


        with SessionLocal() as db:

            records = (

                db.query(
                    CalculationHistoryModel
                )

                .filter(
                    CalculationHistoryModel.user_id
                    ==
                    user_id
                )

                .order_by(
                    CalculationHistoryModel.created_at.desc()
                )

                .limit(
                    limit
                )

                .all()

            )


            return [

                self._serialize(
                    record
                )

                for record
                in records

            ]


    def delete_for_user(
        self,
        user_id: int,
        history_id: int,
    ):

        with SessionLocal() as db:

            record = (

                db.query(
                    CalculationHistoryModel
                )

                .filter(

                    CalculationHistoryModel.id
                    ==
                    history_id,

                    CalculationHistoryModel.user_id
                    ==
                    user_id,

                )

                .first()

            )


            if record is None:

                return False


            db.delete(
                record
            )


            db.commit()


            return True


    def clear_for_user(
        self,
        user_id: int,
    ):

        with SessionLocal() as db:

            records = (

                db.query(
                    CalculationHistoryModel
                )

                .filter(
                    CalculationHistoryModel.user_id
                    ==
                    user_id
                )

                .all()

            )


            count = len(
                records
            )


            for record in records:

                db.delete(
                    record
                )


            db.commit()


            return count


    @staticmethod
    def _serialize(
        record,
    ):

        return {

            "id":
                record.id,

            "calculator_id":
                record.calculator_id,

            "calculator_name":
                record.calculator_name,

            "category":
                record.category,

            "inputs":
                json.loads(
                    record.inputs_json
                ),

            "results":
                json.loads(
                    record.results_json
                ),

            "created_at":
                record.created_at.isoformat(),

        }


history_repository = (
    CalculationHistoryRepository()
)
