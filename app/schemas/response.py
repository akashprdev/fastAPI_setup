from typing import TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class APIResponse[T](BaseModel):
    message: str
    data: T
