from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.auth import UserResponseSchema
from app.schemas.response import APIResponse
from app.services.user_service import get_all_users

router = APIRouter()


@router.get("/", response_model=APIResponse[list[UserResponseSchema]])
async def get_users(db: Session = Depends(get_db)):
    users = await get_all_users(db)

    if not users:
        return APIResponse(message="No users found", data=[])

    return APIResponse(message="Users retrieved successfully", data=users)
