from fastapi.responses import JSONResponse

from app.services.shipments_services import read_shipment_data, write_shipment_data


def get_all_shipments():
    data = read_shipment_data()
    return {"status": True, "message": "fetched successfully", "data": data}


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
            content={"status": False, "message": "id must be a single URL path segment", "data": None},
        )

    weight = shipment.get("weight")
    if type(weight) not in (int, float) or not 0 < weight < float("inf"):
        return JSONResponse(
            status_code=400,
            content={"status": False, "message": "weight must be a positive number", "data": None},
        )

    if not write_shipment_data(shipment):
        return JSONResponse(
            status_code=409,
            content={"status": False, "message": "Shipment ID already exists", "data": None},
        )

    return {"status": True, "message": "Shipment created successfully", "data": shipment}
