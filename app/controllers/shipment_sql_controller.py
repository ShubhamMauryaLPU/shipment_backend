from sqlalchemy import text
from app.config.database import engine
from pydantic import BaseModel
from fastapi import HTTPException


class CreateShipment(BaseModel):
    weight: int
    status: str ="pending"
    origin: str
    destination: str
    user: int


def get_all_shipments():
    query = text("""SELECT * FROM shipments""")
    with engine.connect() as conn:
        result = conn.execute(query)
        shipments = [dict(row) for row in result.mappings().all()]
    return {"success": True, "data": shipments}


def get_shipment_by_user(user_id: int):
    query = text("""
        SELECT
            s.id AS shipment_id,
            s.weight,
            s.status,
            s.origin,
            s.destination,
            u.id AS user_id,
            u.name AS user_name,
            u.email
        FROM shipments AS s
        INNER JOIN users AS u
            ON s.user = u.id
        WHERE u.id = :user_id
    """)
    print(user_id)
    with engine.connect() as conn:
        result = conn.execute(query, {"user_id": user_id})
        shipments = result.mappings().all()

    return {"status": True, "data": shipments}


def create_shipment(shipment: CreateShipment):
    values = shipment.model_dump(exclude_unset=True, exclude_none=True)   
    create_keys = ",".join(values.keys())
    create_fields = ", ".join(f":{key}" for key in values)
    query = text(f"INSERT INTO shipments ({create_keys})VALUES({create_fields})")
    with engine.begin() as conn:
        result = conn.execute(query, values)
        shipment_id = result.lastrowid
    return {
        "success": True,
        "message": "shipment created",
        "data": {"id": shipment_id, **values},
    }
