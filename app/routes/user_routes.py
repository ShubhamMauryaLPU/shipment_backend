from app.controllers.user_controller import get_users,create_user,get_users_by_id,update_user,delete_user
from fastapi import APIRouter, Depends

from app.middlewares.authenticate import authenticate

router=APIRouter(prefix="/users",dependencies=[Depends(authenticate)])
router.add_api_route("",get_users,methods=["GET"],status_code=200)
router.add_api_route("",create_user,methods=["POST"],status_code=201)
router.add_api_route("/{user_id}",get_users_by_id,methods=["GET"],status_code=200)
router.add_api_route("/{user_id}",update_user,methods=["PUT"],status_code=200)
router.add_api_route("/{user_id}",delete_user,methods=["DELETE"],status_code=200)
