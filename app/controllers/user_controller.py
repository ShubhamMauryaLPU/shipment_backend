from app.config.database import engine
from pydantic import BaseModel
from sqlalchemy import text
from fastapi import HTTPException


class UserCreate(BaseModel):
    name: str
    role: str
    age: int
    email: str


class UserUpdate(BaseModel):
    name: str | None = None
    age: int | None = None
    email: str | None = None


def get_users():
    query = "SELECT * FROM users"
    with engine.connect() as conn:
        result = conn.execute(text(query))
        users = [dict(row) for row in result.mappings().all()]
    return {"status": True, "data": users}


def get_users_by_id(user_id):
    query = text("""SELECT * FROM users WHERE id=:id""")
    with engine.connect() as conn:
        result = conn.execute(query, {"id": user_id})
        user = result.mappings().first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return {"status": True, "data": user}


def create_user(user: UserCreate):
    query = text("""INSERT INTO users (name,email,role,age)
            VALUES (:name ,:email,:role,:age)
        """)
    values = user.model_dump()
    with engine.begin() as conn:
        result = conn.execute(query, values)
        user_id = result.lastrowid
    return {"status": True, "data": {"id": user_id, **values}}


def update_user(user_id: int, user: UserUpdate):
    values = user.model_dump(exclude_unset=True)
    if not values:
        raise HTTPException(status_code=400, detail="No fields provided for update")
    set_clause = ", ".join(f"{key} = :{key}" for key in values)
    print(set_clause)

    query = text(f"""
        UPDATE users
        SET {set_clause}
        WHERE id = :id
    """)

    with engine.begin() as conn:
        result = conn.execute(query, {**values, "id": user_id})
        if result.rowcount == 0:
            existing = conn.execute(
                text("SELECT id FROM users WHERE id = :id"), {"id": user_id}
            ).first()
            if existing is None:
                raise HTTPException(status_code=404, detail="User not found")
    return {"status": True, "message": "User updated successfully"}


def delete_user(user_id: int):
    if user_id <= 0:
        raise HTTPException(status_code=400, detail="Invalid user_id")
    query = text("""
        DELETE FROM users
        WHERE id = :id
    """)
    with engine.begin() as conn:
        result = conn.execute(query, {"id": user_id})
        print(result.rowcount)
        if result.rowcount == 0:
            raise HTTPException(status_code=404, detail="User not found")
    return {"status": True, "message": "User deleted successfully"}
