from fastapi import HTTPException, Request, Response
from pydantic import BaseModel, Field, EmailStr, ConfigDict
from sqlalchemy import text
from enum import Enum
from sqlalchemy.exc import IntegrityError
from app.config.database import engine
from app.utils.encryption import hash_password, verify_password
from app.utils.token import TokenUser, sign_access_token
from app.utils.error import raise_http_exception

MYSQL_DUPLICATE_ENTRY = 1062


class UserRole(str, Enum):
    SHIPPER = "shipper"
    EMPLOYEE = "employee"


class LoginUser(BaseModel):
    email: EmailStr = Field(max_length=50)
    password: str = Field(min_length=3, max_length=128)


class RegisterUser(BaseModel):
    model_config = ConfigDict(use_enum_values=True, validate_default=True)
    name: str = Field(min_length=2, max_length=40)
    email: EmailStr = Field(max_length=50)
    password: str = Field(min_length=3, max_length=128)
    role: UserRole
    age: int | None = None


def register(user: RegisterUser):
    if user.role == "admin":
        raise HTTPException(detail="Bad Request", status_code=400)
    query = text("""
    INSERT INTO users (name,role, email,age,password_hash)
    VALUES(:name , :role, :email, :age  ,:password_hash)
""")
    values = {
        "name": user.name,
        "role": user.role,
        "email": user.email.lower(),
        "age": user.age,
        "password_hash": hash_password(user.password),
    }
    try:
        with engine.begin() as conn:
            result = conn.execute(query, values)
            user_id = result.lastrowid
    except IntegrityError as exc:
        if exc.orig.args[0] == MYSQL_DUPLICATE_ENTRY:
            raise HTTPException(status_code=409, detail="Email is already registered")
        raise
    return {
        "status": True,
        "message": "User registred successfully",
        "data": {"id": user_id, "name": user.name, "email": values["email"]},
    }


def login(user: LoginUser, response: Response):
    query = text("""
        SELECT id, name, role, password_hash
        FROM users
        WHERE email = :email
    """)

    with engine.connect() as conn:
        existing_user = (
            conn.execute(query, {"email": user.email.lower()}).mappings().first()
        )

    if existing_user is None or not verify_password(
        user.password, existing_user["password_hash"]
    ):
        raise HTTPException(
            status_code=401,
            detail="User and password must be correct",
        )
    token_user = TokenUser(
        user_id=existing_user["id"],
        role=existing_user["role"],
    )
    token = sign_access_token(token_user)
    response.set_cookie(
        key="token",
        value=token,
        httponly=True,
        samesite="lax",
        path="/",
        secure=False,
        max_age=15 * 60,
    )
    return {
        "status": True,
        "message": "User logged in successfully",
        "user": {
            "id": existing_user["id"],
            "name": existing_user["name"],
            "role": existing_user["role"],
        },
        "token": token,
    }


def Me(request: Request, response: Response):
    current_user: TokenUser = request.state.user
    query = text("SELECT id,name,email,age,role FROM users WHERE id=:id")
    with engine.connect() as conn:
        result = conn.execute(query, {"id": int(current_user.user_id)})
        user = result.mappings().first()
    if user is None:
        response.delete_cookie(
            key="token", path="/", httponly=True, secure=False, samesite="lax"
        )
        raise HTTPException(status_code=404, detail="User not found")

    return {"success": True, "user": dict(user)}
