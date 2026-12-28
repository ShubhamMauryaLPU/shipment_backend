import logging
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.config.database import connect_database, engine
from app.routes.shipment_routes import router as shipment_router
from app.routes.user_routes import router as user_router
from app.routes.shipments_sql_routes import router as shipment_sql_router
from app.routes.auth_routes import router as auth_router

logger = logging.getLogger(__name__)

# MySQL error code -> (HTTP status, message)
INTEGRITY_ERRORS = {
    1062: (409, "Record already exists"),
    1451: (409, "Record is still used by other records"),
    1452: (400, "Related record does not exist"),
}


@asynccontextmanager
async def lifespan(_app: FastAPI):
    connect_database()
    # create_table()
    yield
    engine.dispose()


app = FastAPI(lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=[
        "GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"
    ],
    allow_headers=[
        "Content-Type",
        "X-CSRF-Token"
    ]
)

@app.exception_handler(StarletteHTTPException)
def handle_http_error(request: Request, exc: StarletteHTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"status": False, "message": exc.detail},
        headers=exc.headers,
    )


@app.exception_handler(RequestValidationError)
def handle_validation_error(request: Request, exc: RequestValidationError):
    # Leave out the submitted input, since it can contain a password.
    errors = [
        {"field": ".".join(str(part) for part in e["loc"][1:]), "message": e["msg"]}
        for e in exc.errors()
    ]
    return JSONResponse(
        status_code=422,
        content={"status": False, "message": "Validation failed", "errors": errors},
    )


@app.exception_handler(IntegrityError)
def handle_integrity_error(request: Request, exc: IntegrityError):
    known_error = INTEGRITY_ERRORS.get(exc.orig.args[0])
    if known_error is None:
        return handle_database_error(request, exc)
    status_code, message = known_error
    return JSONResponse(
        status_code=status_code, content={"status": False, "message": message}
    )


@app.exception_handler(SQLAlchemyError)
def handle_database_error(request: Request, exc: SQLAlchemyError):
    logger.error("Database error", exc_info=exc)
    return JSONResponse(
        status_code=500,
        content={"status": False, "message": "Something went wrong, please try again"},
    )


@app.exception_handler(Exception)
def handle_unexpected_error(request: Request, exc: Exception):
    # The server still prints the traceback for these errors.
    return JSONResponse(
        status_code=500,
        content={"status": False, "message": "Something went wrong, please try again"},
    )


app.include_router(shipment_router, prefix="/api/v1")
app.include_router(user_router, prefix="/api/v1")
app.include_router(shipment_sql_router, prefix="/api/v1")
app.include_router(auth_router, prefix="/api/v1")


@app.get("/")
def check_health():
    return {"message": "Python backend is running."}


@app.get("/health")
def check_health_status():
    return {"message": "ready"}
