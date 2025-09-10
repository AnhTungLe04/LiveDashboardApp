from fastapi import FastAPI, WebSocket, Query, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Float
import datetime
from typing import List
import asyncio
import json



#---------------
# Database setup
#---------------

SQLALCHEMY_DATABASE_URL = "sqlite:///../database/versuchsstand.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ORM model
Base = declarative_base()   # Create a base class for declarative class definitions
class SensorData(Base):
    __tablename__ = "versuchsstand_daten"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(String, default=datetime.datetime.utcnow)
    temperatur = Column(Float)
    druck = Column(Float)

# Create the database tables
Base.metadata.create_all(bind=engine)



#--------------
# FastAPI setup
#--------------

# Pydantic model
class SensorDataModel(BaseModel):
    id: int
    timestamp: datetime.datetime
    temperatur: float
    druck: float

    class Config:
        from_attributes = True

app = FastAPI()

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Endpoint to get sensor data with optional field selection
@app.get("/data/")
def get_data(fields: List[str] = Query(None, description='Ausgewählte Daten: Temperatur, Druck'),
             db: Session = Depends(get_db)):
    if not fields:
        return None
    fields.append('timestamp')  # Always include timestamp for temporal records
    field_map = {
        'timestamp': SensorData.timestamp,
        'Temperatur': SensorData.temperatur,
        'Druck': SensorData.druck
    }
    selected_columns = [field_map[field] for field in fields if field in field_map]
    data = db.query(*selected_columns).all()
    data = [dict(zip(fields, row)) for row in data]  # Convert to list of dicts
    return data
    
# Endpoint to create new sensor data (for testing purposes)
@app.post('/data/', response_model=SensorDataModel)
def create_data(data: SensorDataModel):
    db: Session = SessionLocal()
    try:
        db_data = SensorData(
            timestamp=data.timestamp,
            temperatur=data.temperatur,
            druck=data.druck
        )
        db.add(db_data)
        db.commit()
        db.refresh(db_data)
        return db_data
    finally:
        db.close()

# ---------------------
# WebSocket for live dashboard
# ---------------------
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        