from fastapi import APIRouter

from app.controllers.shipments_controller import add_shipment, get_all_shipments, get_shipment_by_id

router = APIRouter(prefix="/shipments", tags=["shipments"])
router.add_api_route("", get_all_shipments, methods=["GET"])
router.add_api_route("", add_shipment, methods=["POST"], status_code=201)
router.add_api_route("/{shipment_id}", get_shipment_by_id, methods=["GET"])

