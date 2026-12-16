from app.controllers.user_controller import get_users,create_user,get_users_by_id
from fastapi import APIRouter

router=APIRouter(prefix="/users")
router.add_api_route("",get_users,methods=["GET"],status_code=200)
router.add_api_route("/{user_id}",get_users_by_id,methods=["GET"],status_code=200)
router.add_api_route("",create_user,methods=["POST"],status_code=201)