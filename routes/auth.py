from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from schema import (
    UserCreate,
    UserResponse,
    Token,
    LoginRequest
)

from auth import (
    create_user,
    authenticate_user,
    create_access_token
)


router = APIRouter()


# ==========================================
# REGISTER
# ==========================================

@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register(
    user_detail: UserCreate,
    db: Session = Depends(get_db)
):

    user = create_user(
        db=db,
        username=user_detail.username,
        email=user_detail.email,
        password=user_detail.password
    )

    return user


# ==========================================
# LOGIN
# ==========================================

@router.post(
    "/login",
    response_model=Token
)
def login(
    login_data: LoginRequest,
    db: Session = Depends(get_db)
):

    user = authenticate_user(
        db,
        login_data.username,
        login_data.password
    )

    if not user:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password"
        )

    access_token = create_access_token(
        data={
            "sub": str(user.id),
            "username": user.username
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }