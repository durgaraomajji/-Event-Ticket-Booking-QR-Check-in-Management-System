from pydantic import BaseModel
from pydantic import EmailStr
from pydantic import Field

from app.enums import UserRole


class UserCreate(BaseModel):

    name: str = Field(
        min_length=2,
        max_length=100
    )

    email: EmailStr

    password: str = Field(
        min_length=6,
        max_length=100
    )

    role: UserRole


class UserLogin(BaseModel):

    email: EmailStr

    password: str = Field(
        min_length=6,
        max_length=100
    )


class UserResponse(BaseModel):

    id: int
    name: str
    email: EmailStr
    role: UserRole

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):

    access_token: str
    token_type: str