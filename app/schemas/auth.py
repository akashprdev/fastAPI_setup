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
    message: str
    data: UserResponseSchema
    token: str


class UsersListResponseSchema(BaseModel):
    message: str
    data: list[UserResponseSchema]


class TokenSchema(BaseModel):
    access_token: str
    token_type: str
