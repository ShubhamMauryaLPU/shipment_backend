from datetime import datetime, timedelta, timezone
from fastapi import HTTPException
import jwt
import os

token_secret = os.environ["AUTH_SECRET_KEY"]


def sign_access_token(user: dict) -> str:
    token = jwt.encode(
        {"user": user, "exp": datetime.now(timezone.utc) + timedelta(minutes=15)},
        token_secret,
        algorithm=["HS256"],
    )
    return token

def decode_token(token: str):
    try:
        payload = jwt.decode(
            token,
            token_secret,
            algorithms=["HS256"],
            options={"require": ["exp", "user"]}
        )
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=401,
            detail="Token has expired"
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )