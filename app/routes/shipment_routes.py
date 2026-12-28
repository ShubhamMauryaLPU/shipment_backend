from fastapi import APIRouter, Depends

from app.middlewares.authenticate import authenticate
from app.controllers.shipments_controller import (
    add_shipment,
    get_all_shipments,
    get_shipment_by_id,
    update_shipment,
    delete_shipment,
    get_all_shipment_with_filteration,
)

router = APIRouter(
    prefix="/shipments",
    tags=["shipments"],
    dependencies=[Depends(authenticate)],
)
router.add_api_route("", get_all_shipments, methods=["GET"])
router.add_api_route("", add_shipment, methods=["POST"], status_code=201)
router.add_api_route(
    "/filter", get_all_shipment_with_filteration, methods=["GET"], status_code=200
)
router.add_api_route("/{shipment_id}", get_shipment_by_id, methods=["GET"])
router.add_api_route("/{shipment_id}", update_shipment, methods=["PATCH"])
router.add_api_route("/{shipment_id}", delete_shipment, methods=["DELETE"])
