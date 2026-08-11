from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr


class RegisterUserSchema(BaseModel):
    email: EmailStr
    password: str
    name: str


class LoginUserSchema(BaseModel):
    email: EmailStr
    password: str


class UserResponseSchema(BaseModel):
    id: int
    email: EmailStr
    name: str
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class AuthResponseSchema(BaseModel):
    user: UserResponseSchema
    token: str | None = None


class TokenSchema(BaseModel):
    access_token: str
    token_type: str
