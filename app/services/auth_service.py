from fastapi import Depends, HTTPException, status
from pwdlib import PasswordHash
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.repositories.user_repository import create_user, get_user_by_email
from app.schemas.auth import RegisterUserSchema


async def register_user(
    user: RegisterUserSchema,
    db: Session = Depends(get_db),
):
    existing_user = get_user_by_email(db, user.email)

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="Email already registered"
        )

    password_hash = PasswordHash.recommended()

    new_user = create_user(db, user.email, password_hash.hash(user.password), user.name)
    return new_user


async def login_user(email: str, password: str, db: Session = Depends(get_db)):
    exit_user = get_user_by_email(db, email)

    if not exit_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )

    password_hash = PasswordHash.recommended()
    decode_password = password_hash.verify(password, exit_user.hashed_password)

    if not decode_password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid password"
        )

    return exit_user
