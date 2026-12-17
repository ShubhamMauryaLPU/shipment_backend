from fastapi import APIRouter

from app.controllers.shipment_sql_controller import create_shipment, get_all_shipments,get_shipment_by_user


router = APIRouter(prefix="/shipments-sql", tags=["shipments"])
router.add_api_route("", get_all_shipments, methods=["GET"], status_code=200)
router.add_api_route("", create_shipment, methods=["POST"], status_code=201)
router.add_api_route("/{user_id}", get_shipment_by_user, methods=["GET"], status_code=200)