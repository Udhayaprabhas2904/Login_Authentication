from datetime import datetime, timedelta, timezone
from typing import Optional

from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from sqlalchemy import or_
from fastapi import HTTPException, status, Depends
from fastapi.security import OAuth2PasswordBearer

from database import get_db

import secrets
import os

from dotenv import load_dotenv

from models import User, RefreshToken


# Load environment variables
load_dotenv()


# ---------------- JWT CONFIGURATION ----------------

SECRET_KEY = os.getenv(
    "SECRET_KEY",
    "your-secret-key-change-in-production"
)

ALGORITHM = os.getenv(
    "ALGORITHM",
    "HS256"
)

ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv(
        "ACCESS_TOKEN_EXPIRE_MINUTES",
        "30"
    )
)

REFRESH_TOKEN_EXPIRE_DAYS = int(
    os.getenv(
        "REFRESH_TOKEN_EXPIRE_DAYS",
        "7"
    )
)
oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)


# ---------------- PASSWORD HASHING ----------------

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


def verify_password(
    plain_password: str,
    hashed_password: str
) -> bool:

    return pwd_context.verify(
        plain_password,
        hashed_password
    )


def get_password_hash(
    password: str
) -> str:

    return pwd_context.hash(password)


# ---------------- JWT FUNCTIONS ----------------

def create_access_token(
    data: dict,
    expires_delta: Optional[timedelta] = None
) -> str:

    to_encode = data.copy()

    expire = datetime.now(
        timezone.utc
    ) + (
        expires_delta
        or timedelta(
            minutes=ACCESS_TOKEN_EXPIRE_MINUTES
        )
    )

    to_encode["exp"] = expire

    encoded_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return encoded_jwt


def decode_token(
    token: str
) -> dict:

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_id = payload.get("sub")

        if user_id is None:

            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token",
                headers={
                    "WWW-Authenticate": "Bearer"
                }
            )

        return payload

    except JWTError:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={
                "WWW-Authenticate": "Bearer"
            }
        )


# ---------------- REFRESH TOKEN FUNCTIONS ----------------

def create_refresh_token(
    db: Session,
    user_id: int
) -> str:

    token = secrets.token_urlsafe(32)

    expires_at = (
        datetime.now(timezone.utc)
        + timedelta(
            days=REFRESH_TOKEN_EXPIRE_DAYS
        )
    )

    db_token = RefreshToken(
        user_id=user_id,
        token=token,
        expires_at=expires_at,
        revoked=False
    )

    db.add(db_token)
    db.commit()
    db.refresh(db_token)

    return token


def verify_refresh_token(
    db: Session,
    token: str
) -> User:

    db_token = db.query(
        RefreshToken
    ).filter(
        RefreshToken.token == token,
        RefreshToken.revoked == False
    ).first()

    if not db_token:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token"
        )

    current_time = datetime.now(
        timezone.utc
    )

    if db_token.expires_at < current_time:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token expired"
        )

    user = db.query(
        User
    ).filter(
        User.id == db_token.user_id
    ).first()

    if not user or not user.is_active:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found or inactive"
        )

    return user


def revoke_refresh_token(
    db: Session,
    token: str
) -> None:

    db_token = db.query(
        RefreshToken
    ).filter(
        RefreshToken.token == token
    ).first()

    if db_token:

        db_token.revoked = True

        db.commit()


def revoke_all_user_tokens(
    db: Session,
    user_id: int
) -> None:

    db.query(
        RefreshToken
    ).filter(
        RefreshToken.user_id == user_id,
        RefreshToken.revoked == False
    ).update(
        {
            "revoked": True
        }
    )

    db.commit()


def delete_expired_tokens(
    db: Session
) -> None:

    db.query(
        RefreshToken
    ).filter(
        RefreshToken.expires_at
        < datetime.now(timezone.utc)
    ).delete(
        synchronize_session=False
    )

    db.commit()


# ---------------- USER AUTHENTICATION ----------------

def authenticate_user(
    db: Session,
    username: str,
    password: str
) -> Optional[User]:

    user = db.query(
        User
    ).filter(
        or_(
            User.username == username,
            User.email == username
        )
    ).first()

    if not user:

        return None

    if not user.is_active:

        return None

    if not verify_password(
        password,
        user.hashed_password
    ):

        return None

    return user


# ---------------- USER QUERY FUNCTIONS ----------------

def get_user_by_username(
    db: Session,
    username: str
) -> Optional[User]:

    return db.query(
        User
    ).filter(
        User.username == username
    ).first()


def get_user_by_email(
    db: Session,
    email: str
) -> Optional[User]:

    return db.query(
        User
    ).filter(
        User.email == email
    ).first()


def get_user_by_id(
    db: Session,
    user_id: int
) -> Optional[User]:

    return db.query(
        User
    ).filter(
        User.id == user_id
    ).first()


# ---------------- CREATE USER ----------------

def create_user(
    db: Session,
    username: str,
    email: str,
    password: str
) -> User:

    existing_username = get_user_by_username(
        db,
        username
    )

    if existing_username:

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already registered"
        )

    existing_email = get_user_by_email(
        db,
        email
    )

    if existing_email:

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    hashed_password = get_password_hash(
        password
    )

    db_user = User(
        username=username,
        email=email,
        hashed_password=hashed_password,
        is_active=True
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user
def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
) -> User:

    payload = decode_token(token)

    user_id = int(payload["sub"])

    user = get_user_by_id(db, user_id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Inactive user",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return user