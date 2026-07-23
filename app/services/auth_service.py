from fastapi import HTTPException
from fastapi import status

from sqlalchemy.orm import Session

from app.models.user import User

from app.oauth2 import create_access_token

from app.schemas.auth import UserCreate

from app.utils import hash_password
from app.utils import verify_password


def register_user(
    user_data: UserCreate,
    db: Session
):

    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_user:

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    user = User(
        name=user_data.name,
        email=user_data.email,
        password=hash_password(
            user_data.password
        ),
        role=user_data.role.value
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def login_user(
    email: str,
    password: str,
    db: Session
):

    user = db.query(User).filter(
        User.email == email
    ).first()

    if user is None:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    if not verify_password(
        password,
        user.password
    ):

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    access_token = create_access_token(
        user_id=user.id,
        role=user.role
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }