from fastapi.responses import JSONResponse
from app.config.database import engine
from sqlalchemy import text
from app.services.shipments_services import (
    read_shipment_data,
    update_shipment_service,
    write_shipment_data,
    delete_shipment_service,
    get_allshipment_with_filteration,
)


# def get_all_shipments():
#     data = read_shipment_data()
#     return {"status": True, "message": "fetched successfully", "data": data}


query = """
CREATE TABLE users(
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    email VARCHAR(50) NOT NULL,
    age INT 
)
"""


def get_all_shipments():
    with engine.connect() as conn:
        result = conn.execute(text(query))
    return {"status": True, "message": "fetched successfully","data":result}


def get_shipment_by_id(shipment_id: str):
    data = read_shipment_data(shipment_id)
    if data is None:
        return JSONResponse(status_code=404, content={"detail": "Shipment not found"})
    return {"success": True, "data": data}


def add_shipment(shipment: dict):
    text_fields = ("id", "status", "origin", "destination")
    for field in text_fields:
        value = shipment.get(field)
        if not isinstance(value, str) or not value.strip():
            return JSONResponse(
                status_code=400,
                content={
                    "status": False,
                    "message": f"{field} must be a non-empty string",
                    "data": None,
                },
            )

    shipment_id = shipment["id"]
    if "/" in shipment_id or "\\" in shipment_id or shipment_id in (".", ".."):
        return JSONResponse(
            status_code=400,
            content={
                "status": False,
                "message": "id must be a single URL path segment",
                "data": None,
            },
        )

    weight = shipment.get("weight")
    if type(weight) not in (int, float) or not 0 < weight < float("inf"):
        return JSONResponse(
            status_code=400,
            content={
                "status": False,
                "message": "weight must be a positive number",
                "data": None,
            },
        )

    if not write_shipment_data(shipment):
        return JSONResponse(
            status_code=409,
            content={
                "status": False,
                "message": "Shipment ID already exists",
                "data": None,
            },
        )

    return {
        "status": True,
        "message": "Shipment created successfully",
        "data": shipment,
    }


def update_shipment(shipment_id: str, shipment: dict):
    if not shipment_id or not shipment_id.strip():
        return JSONResponse(
            status_code=400, content={"detail": "Shipment ID is required"}
        )
    if not shipment:
        return JSONResponse(
            status_code=400, content={"detail": "Provide at least one field to update"}
        )

    text_fields = ("status", "origin", "destination")
    for field, value in shipment.items():
        if field in text_fields:
            if not isinstance(value, str) or not value.strip():
                return JSONResponse(
                    status_code=400,
                    content={"detail": f"{field} must be a non-empty string"},
                )
        elif field == "weight":
            if (
                not isinstance(value, (int, float))
                or isinstance(value, bool)
                or not 0 < value < float("inf")
            ):
                return JSONResponse(
                    status_code=400,
                    content={"detail": "weight must be a positive number"},
                )
        else:
            return JSONResponse(
                status_code=400, content={"detail": f"{field} cannot be updated"}
            )

    updated_shipment = update_shipment_service(shipment, shipment_id)
    if updated_shipment is None:
        return JSONResponse(status_code=404, content={"detail": "Shipment not found"})
    return {"success": True, "data": updated_shipment}


def delete_shipment(shipment_id: str):
    if not shipment_id or not shipment_id.strip():
        return JSONResponse(
            status_code=400, content={"detail": "shipment id is required"}
        )
    deleted_shipment = delete_shipment_service(shipment_id)
    if deleted_shipment is None:
        return JSONResponse(status_code=404, content={"detail": "Shipment not found"})
    return {"success": True, "data": deleted_shipment}


def get_all_shipment_with_filteration(
    weight: int | None = None,
    status: str | None = None,
    origin: str | None = None,
    destination: str | None = None,
    page: int = 1,
    limit: int = 5,
    sort_by: str = "weight",
    order: str = "asc",
):
    if weight is not None and (
        not isinstance(weight, (int, float)) or not 0 < weight < float("inf")
    ):
        return JSONResponse(
            status_code=400,
            content={
                "detail": "weight must be a float or integer and must be greater than 0"
            },
        )
    data = get_allshipment_with_filteration(
        weight, status, origin, destination, page, limit, sort_by, order
    )
    return {"success": True, "count": len(data), "data": data}
