from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config.database import connect_database, engine
from app.routes.shipment_routes import router as shipment_router
from app.routes.user_routes import router as user_router
from app.routes.shipments_sql_routes import router as shipment_sql_router
@asynccontextmanager
async def lifespan(_app: FastAPI):
    connect_database()
    # create_table()
    yield
    engine.dispose()

app = FastAPI(lifespan=lifespan)


app.include_router(shipment_router, prefix="/api/v1")
app.include_router(user_router,prefix="/api/v1")
app.include_router(shipment_sql_router,prefix="/api/v1")
@app.get("/")
def check_health():
    return {"message": "Python backend is running."}


@app.get("/health")
def check_health_status():
    return {"message": "ready"}
