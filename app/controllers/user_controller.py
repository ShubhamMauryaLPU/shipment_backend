from app.config.database import engine
from pydantic import BaseModel
from sqlalchemy import text


class UserCreate(BaseModel):
    name: str
    role: str
    age: int
    email: str


def get_users():
    query = "SELECT * FROM users"
    with engine.connect() as conn:
        result = conn.execute(text(query))
        users = [dict(row) for row in result.mappings().all()]
    return {"status": True, "data": users}

def get_users_by_id(user_id):
    query=text("""SELECT * FROM users WHERE id=:id""")
    with engine.connect() as conn:
        result=conn.execute(query,{"id":user_id})
        user= result.mappings().first()
    return {"status": True, "data": user}

def create_user(user: UserCreate):
    query = text("""INSERT INTO users (name,email,role,age)
            VALUES (:name ,:email,:role,:age)
        """)
    values = user.model_dump()
    print("29",values)
    with engine.begin() as conn:
        result = conn.execute(
            query, values
        )
        user_id = result.lastrowid
    return {"status": True, "data": {"id": user_id, **values}}
