from fastapi import HTTPException, Request, Depends
from pydantic import ValidationError
from app.utils.token import TokenUser
from app.middlewares.authenticate import authenticate


def require_roles(*allowed_roles: str):
    async def check_role(
        user: TokenUser = Depends(authenticate),
    ) -> TokenUser:
        if user.role not in allowed_roles:
            raise HTTPException(status_code=403, detail="Forbidden")
        return user

    return check_role
