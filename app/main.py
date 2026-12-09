import json
from fastapi import FastAPI
from app.routes.shipment_routes import router as shipment_router

app=FastAPI()


app.include_router(shipment_router,prefix="/api/v1")
@app.get("/")
def checkHealth():
    return {"message":"Python backend is running."}


@app.get("/health")
def checkHealth():
    return {"message":"ready"}