from app.controllers.user_controller import get_users,create_user
from fastapi import APIRouter

router=APIRouter(prefix="/users")
router.add_api_route("",get_users,methods=["GET"],status_code=200)
router.add_api_route("",create_user,methods=["POST"],status_code=201)