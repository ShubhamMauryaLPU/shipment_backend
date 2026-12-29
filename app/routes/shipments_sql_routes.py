from fastapi import APIRouter, Depends

from app.middlewares.authenticate import authenticate
from app.controllers.shipment_sql_controller import (
    create_shipment,
    get_all_shipments,
    get_shipment_by_user,
    get_shipment_by_id,
    update_shipment_by_id,
    delete_shipment,
    search_shipment_by_origin_dest,
    get_shipment_counts_by_status,
    get_top_destinations,
    get_user_shipment_summary
)
from app.middlewares.role_authorize import require_roles
router = APIRouter(
    prefix="/shipments-sql",
    tags=["shipments"],
    dependencies=[Depends(authenticate)],
)

router.add_api_route(
    "/group-by-status", get_shipment_counts_by_status, methods=["GET"], status_code=200
)
router.add_api_route(
    "/by-top-dest/{limit}", get_top_destinations, methods=["GET"], status_code=200
)
router.add_api_route(
    "/user/{user_id}", get_shipment_by_user, methods=["GET"], status_code=200
)
router.add_api_route(
    "/user/{user_id}/summary", get_user_shipment_summary, methods=["GET"], status_code=200
)
router.add_api_route(
    "/search", search_shipment_by_origin_dest, methods=["GET"], status_code=200
)
router.add_api_route("", get_all_shipments, methods=["GET"], status_code=200,dependencies=[Depends(require_roles("employee"))])
router.add_api_route("", create_shipment, methods=["POST"], status_code=201)
router.add_api_route(
    "/{shipment_id}", get_shipment_by_id, methods=["GET"], status_code=200
)
router.add_api_route(
    "/{shipment_id}", update_shipment_by_id, methods=["PUT"], status_code=200
)
router.add_api_route(
    "/{shipment_id}", delete_shipment, methods=["DELETE"], status_code=200
)
