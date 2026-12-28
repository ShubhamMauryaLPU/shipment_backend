from sqlalchemy import text
from app.config.database import engine
from pydantic import BaseModel, ConfigDict, Field
from fastapi import HTTPException
from enum import Enum


class ShipmentStatus(str, Enum):
    PENDING = "pending"
    IN_TRANSIT = "in_transit"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"

class CreateShipment(BaseModel):
    model_config = ConfigDict(use_enum_values=True, validate_default=True)
    weight: int = Field(gt=0)
    status: ShipmentStatus = ShipmentStatus.PENDING
    origin: str = Field(min_length=2)
    destination: str = Field(min_length=2)
    user: int

class UpdateShipment(BaseModel):
    model_config = ConfigDict(use_enum_values=True, validate_default=True)
    weight: int | None = None
    status: ShipmentStatus | None = None
    destination: str | None = None
    origin: str | None = None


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


def get_shipment_by_id(shipment_id):
    query = text("SELECT * FROM shipments WHERE id = :id")

    with engine.connect() as conn:
        result = conn.execute(query, {"id": shipment_id})
        shipment = result.mappings().first()

    if shipment is None:
        raise HTTPException(status_code=404, detail="Shipment not found")

    return {
        "status": True,
        "message": "Shipment fetched successfully.",
        "data": dict(shipment),
    }


def update_shipment_by_id(shipment_id: str, shipment: UpdateShipment):
    values = shipment.model_dump(exclude_unset=True)
    if not values:
        raise HTTPException(status_code=400, detail="No fields provided for update")
    set_clause = ", ".join(f"{key} = :{key}" for key in values)
    query = text(f"""
    UPDATE shipments
    SET {set_clause}
    WHERE id = :id
""")
    with engine.begin() as conn:
        conn.execute(query, {**values, "id": shipment_id})
        result = conn.execute(
            text("SELECT * FROM shipments WHERE id = :id"), {"id": shipment_id}
        )
        updated_shipment = result.mappings().first()
        if updated_shipment is None:
            raise HTTPException(status_code=404, detail="No shipment found")
    return {
        "status": True,
        "message": "shipment updated successfully",
        "data": dict(updated_shipment),
    }


def delete_shipment(shipment_id: str):
    print(shipment_id)
    query = text("""
    DELETE FROM shipments WHERE id=:id
""")
    with engine.begin() as conn:
        result = conn.execute(query, {"id": shipment_id})
        if result.rowcount == 0:
            raise HTTPException(status_code=404, detail="No shipment found")
    return {
        "status": True,
        "message": "shipment updated successfully",
    }


def search_shipment_by_origin_dest(search_key: str):
    query = text("""
        SELECT *
        FROM shipments
        WHERE origin LIKE :search
        OR destination LIKE :search
    """)

    with engine.connect() as conn:
        result = conn.execute(query, {"search": f"%{search_key}%"})
        shipments = result.mappings().all()

    return {
        "status": True,
        "message": "Shipments fetched successfully",
        "count": len(shipments),
        "data": [dict(shipment) for shipment in shipments],
    }


def get_shipment_counts_by_status():
    query = text("""
    SELECT status, COUNT(*) AS total FROM shipments 
    GROUP BY status
""")
    with engine.begin() as conn:
        result = conn.execute(query)
        shipments = result.mappings().all()
    return {
        "status": True,
        "message": "Shipments fetched successfully",
        "count": len(shipments),
        "data": [dict(shipment) for shipment in shipments],
    }


def get_top_destinations(limit: int):
    if limit <= 0:
        raise HTTPException(
            status_code=400, detail="Limit must be greater than zero"
        )
    query = text("""
    SELECT status, COUNT(*) AS total FROM shipments
    WHERE status IS NOT NULL
    GROUP BY status
    ORDER BY total DESC
    LIMIT :limit
""")
    with engine.begin() as conn:
        result = conn.execute(query, {"limit": limit})
        shipments = result.mappings().all()
    return {
        "status": True,
        "message": "Shipments fetched successfully",
        "count": len(shipments),
        "data": [dict(shipment) for shipment in shipments],
    }


def get_user_shipment_summary(user_id: int):
    query = text("""
        SELECT
            u.id,
            u.name,
            u.email,
            COUNT(s.id) AS total_shipments,
            COALESCE(SUM(s.weight), 0) AS total_weight,
            SUM(CASE WHEN s.status = 'pending' THEN 1 ELSE 0 END) AS pending,
            SUM(CASE WHEN s.status = 'in_transit' THEN 1 ELSE 0 END) AS in_transit,
            SUM(CASE WHEN s.status = 'delivered' THEN 1 ELSE 0 END) AS delivered,
            SUM(CASE WHEN s.status = 'cancelled' THEN 1 ELSE 0 END) AS cancelled
        FROM users AS u
        LEFT JOIN shipments AS s
            ON s.user = u.id
        WHERE u.id = :user_id
        GROUP BY u.id, u.name, u.email
""")
    with engine.connect() as conn:
        result = conn.execute(query, {"user_id": user_id})
        row = result.mappings().first()

    if row is None:
        raise HTTPException(status_code=404, detail="User not found")
    data = dict(row)
    return {
        "status": True,
        "message": "User shipment summary fetched successfully",
        "data": {
            "user": {"id": data["id"], "name": data["name"], "email": data["email"]},
            "summary": {
                "total_shipments": data["total_shipments"],
                "total_weight": data["total_weight"],
                "shipments_by_status": {
                    "pending": data["pending"],
                    "in_transit": data["in_transit"],
                    "delivered": data["delivered"],
                    "cancelled": data["cancelled"],
                },
            },
        },
    }

