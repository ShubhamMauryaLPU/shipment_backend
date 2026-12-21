from fastapi import APIRouter

from app.controllers.shipment_sql_controller import (
    create_shipment,
    get_all_shipments,
    get_shipment_by_user,
    get_shipment_by_id,
    update_shipment_by_id,
    delete_shipment,
    search_shipment_by_origin_dest
)

router = APIRouter(prefix="/shipments-sql", tags=["shipments"])
router.add_api_route("", get_all_shipments, methods=["GET"], status_code=200)
router.add_api_route("", create_shipment, methods=["POST"], status_code=201)
router.add_api_route(
    "/{user_id}/user", get_shipment_by_user, methods=["GET"], status_code=200
)
router.add_api_route(
    "/{shipment_id}", get_shipment_by_id, methods=["GET"], status_code=200
)
router.add_api_route(
    "/{shipment_id}", update_shipment_by_id, methods=["PUT"], status_code=200
)
router.add_api_route(
    "/{shipment_id}", delete_shipment, methods=["DELETE"], status_code=200
)
router.add_api_route(
    "/{search_key}", search_shipment_by_origin_dest, methods=["GET"], status_code=200
)
