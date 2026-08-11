from fastapi import APIRouter

from app.router.v1.endpoints import auth, health, user

router = APIRouter()


router.include_router(
    health.router,
    prefix="/health",
    tags=["Health"],
)

router.include_router(
    auth.router,
    prefix="/auth",
    tags=["Auth"],
)

router.include_router(
    user.router,
    prefix="/users",
    tags=["Users"],
)
