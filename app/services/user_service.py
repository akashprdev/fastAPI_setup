from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.user import User


async def get_all_users(db: Session):
    return db.scalars(select(User).order_by(User.created_at.desc())).all()
