
"""
Authenticated calculation-history API.
"""


from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Query,
)


from backend.api.auth import (
    get_current_user,
)


from backend.database.history import (
    history_repository,
)


router = APIRouter(

    prefix="/api/history",

    tags=["history"],

)


@router.get("")
def list_history(

    limit: int = Query(

        default=50,

        ge=1,

        le=200,

    ),

    user=Depends(
        get_current_user
    ),

):

    records = (
        history_repository.list_for_user(

            user.id,

            limit,

        )
    )


    return {

        "count":
            len(records),

        "history":
            records,

    }


@router.delete(
    "/{history_id}"
)
def delete_history(

    history_id: int,

    user=Depends(
        get_current_user
    ),

):

    deleted = (
        history_repository.delete_for_user(

            user.id,

            history_id,

        )
    )


    if not deleted:

        raise HTTPException(

            status_code=404,

            detail="History record not found.",

        )


    return {

        "deleted":
            True,

        "history_id":
            history_id,

    }


@router.delete("")
def clear_history(

    user=Depends(
        get_current_user
    ),

):

    count = (
        history_repository.clear_for_user(
            user.id
        )
    )


    return {

        "deleted":
            count,

    }
