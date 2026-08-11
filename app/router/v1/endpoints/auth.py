from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.jwt import create_access_token
from app.db.session import get_db
from app.schemas.auth import (
    AuthResponseSchema,
    LoginUserSchema,
    RegisterUserSchema,
    UserResponseSchema,
)
from app.schemas.response import APIResponse
from app.services.auth_service import login_user, register_user

router = APIRouter()


@router.post(
    "/register",
    response_model=APIResponse[AuthResponseSchema],
    status_code=status.HTTP_201_CREATED,
)
async def register(data: RegisterUserSchema, db: Session = Depends(get_db)):
    user = await register_user(data, db)

    return APIResponse(message="User registered successfully", data=user)


@router.post("/login", response_model=APIResponse[AuthResponseSchema])
async def login(data: LoginUserSchema, db: Session = Depends(get_db)):
    user = await login_user(data.email, data.password, db)
    token = create_access_token(data={"sub": user.email})

    return APIResponse(
        message="User logged in successfully",
        data=AuthResponseSchema(
            user=UserResponseSchema.model_validate(user), token=token
        ),
    )
