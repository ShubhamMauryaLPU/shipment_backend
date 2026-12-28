from fastapi import HTTPException, Request
from pydantic import ValidationError
from app.utils.token import TokenUser, decode_token


async def authenticate(request: Request) -> TokenUser:
    authorization = request.headers.get("Authorization", "")
    scheme, separator, token = authorization.partition(" ")
    if not separator or scheme.lower() != "bearer" or not token.strip():
        raise HTTPException(
            status_code=401,
            detail="Authentication required",
            headers={"WWW-Authenticate": "Bearer"},
        )

    try:
        claims = decode_token(token.strip())
        user = TokenUser(user_id=claims["sub"], role=claims["role"])
    except HTTPException as exc:
        raise HTTPException(
            status_code=401,
            detail=exc.detail,
            headers={"WWW-Authenticate": "Bearer"},
        ) from exc
    except (KeyError, ValidationError) as exc:
        raise HTTPException(
            status_code=401,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"},
        ) from exc

    request.state.user = user
    return user
