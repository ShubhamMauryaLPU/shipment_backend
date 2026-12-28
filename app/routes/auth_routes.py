from app.controllers.auth_controller import register, login
from fastapi import APIRouter

router = APIRouter(prefix="/auth")


router.add_api_route("/register", register, methods=["POST"], status_code=201)
router.add_api_route("/login", login, methods=["POST"], status_code=200)
