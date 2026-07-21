from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from dependencies import require_admin

from database import get_db
from models import User

from schema import UserResponse

from auth import get_user_by_id


router = APIRouter()


# ---------------- GET ALL USERS ----------------

@router.get(
    "/",
    response_model=list[UserResponse]
)
def get_all_users(
    db: Session = Depends(get_db)
):

    return db.query(User).all()


# ---------------- GET USER BY ID ----------------

@router.get(
    "/{user_id}",
    response_model=UserResponse
)
def get_user_by_id_route(
    user_id: int,
    db: Session = Depends(get_db)
):

    user = get_user_by_id(
        db=db,
        user_id=user_id
    )

    if not user:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return user