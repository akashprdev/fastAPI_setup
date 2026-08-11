from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.auth import UsersListResponseSchema
from app.services.user_service import get_all_users

router = APIRouter()


@router.get("/", response_model=UsersListResponseSchema)
async def get_users(db: Session = Depends(get_db)):
    users = await get_all_users(db)

    if not users:
        return {"message": "No users found", "data": []}

    return {"message": "Users retrieved successfully", "data": users}
