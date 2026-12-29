from app.controllers.auth_controller import register, login, Me
from fastapi import APIRouter, Depends
from app.middlewares.authenticate import authenticate
router = APIRouter(prefix="/auth")


router.add_api_route("/register", register, methods=["POST"], status_code=201)
router.add_api_route("/login", login, methods=["POST"], status_code=200)
router.add_api_route(
    "/me", Me, methods=["GET"], status_code=200, dependencies=[Depends(authenticate)]
)
