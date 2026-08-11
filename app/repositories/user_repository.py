from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.user import User


def get_user_by_email(db: Session, email: str):
    return db.scalar(select(User).where(User.email == email))


def create_user(db: Session, email: str, hashed_password: str, name: str):
    new_user = User(email=email, hashed_password=hashed_password, name=name)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
