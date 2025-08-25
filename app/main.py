# app/main.py
from fastapi import FastAPI, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from app.db import Base, engine, get_db
from app import models, schemas, crud

app = FastAPI(title="API Vehículos", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

@app.get("/", tags=["health"])
def root():
    return {"message": "API Vehículos OK"}

@app.post("/vehicles", response_model=schemas.VehicleOut, status_code=201, tags=["vehicles"])
def create_vehicle(payload: schemas.VehicleCreate, db: Session = Depends(get_db)):
    return crud.create_vehicle(db, payload)

@app.get("/vehicles", response_model=list[schemas.VehicleOut], tags=["vehicles"])
def list_vehicles(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    db: Session = Depends(get_db),
):
    return crud.list_vehicles(db, skip=skip, limit=limit)

@app.get("/vehicles/{vehicle_id}", response_model=schemas.VehicleOut, tags=["vehicles"])
def get_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    return crud.get_vehicle(db, vehicle_id)

@app.put("/vehicles/{vehicle_id}", response_model=schemas.VehicleOut, tags=["vehicles"])
def update_vehicle(vehicle_id: int, payload: schemas.VehicleUpdate, db: Session = Depends(get_db)):
    return crud.update_vehicle(db, vehicle_id, payload)

@app.delete("/vehicles/{vehicle_id}", status_code=204, tags=["vehicles"])
def delete_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    crud.delete_vehicle(db, vehicle_id)
    return
