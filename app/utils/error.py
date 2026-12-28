from typing import NoReturn
from fastapi import HTTPException
from pydantic import BaseModel, Field


class HTTPExceptionDetails(BaseModel):
    detail: str
    status_code: int = Field(ge=100, le=599)


def raise_http_exception(error: HTTPExceptionDetails) -> NoReturn:
    raise HTTPException(status_code=error.status_code, detail=error.detail)
