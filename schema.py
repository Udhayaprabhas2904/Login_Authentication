from pydantic import BaseModel, EmailStr, Field


# ==============================
# USER SCHEMAS
# ==============================

class UserCreate(BaseModel):

    username: str = Field(
        min_length=3,
        max_length=50
    )

    email: EmailStr

    password: str = Field(
        min_length=6,
        max_length=100
    )


class LoginRequest(BaseModel):

    username: str

    password: str


class UserUpdate(BaseModel):

    username: str = Field(
        min_length=3,
        max_length=50
    )

    email: EmailStr


class UserResponse(BaseModel):

    id: int

    username: str

    email: EmailStr

    is_active: bool

    is_admin: bool

    class Config:

        from_attributes = True


# ==============================
# TOKEN SCHEMA
# ==============================

class Token(BaseModel):

    access_token: str

    token_type: str


# ==============================
# TASK SCHEMAS
# ==============================

class TaskCreate(BaseModel):

    task_name: str = Field(
        min_length=1,
        max_length=100
    )

    description: str | None = None

    time_limit: int | None = None

    status: str = "Pending"


class TaskUpdate(BaseModel):

    task_name: str = Field(
        min_length=1,
        max_length=100
    )

    description: str | None = None

    time_limit: int | None = None

    status: str


class TaskResponse(BaseModel):

    id: int

    task_name: str

    description: str | None

    time_limit: int | None

    status: str

    user_id: int | None

    class Config:

        from_attributes = True