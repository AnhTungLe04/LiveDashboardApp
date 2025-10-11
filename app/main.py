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

from fastapi import BackgroundTasks



#---------------
# Database setup
#---------------

# SQLALCHEMY_DATABASE_URL = "sqlite:///../database/versuchsstand.db"
SQLALCHEMY_DATABASE_URL = "sqlite:///database/versuchsstand.db"
# SQLALCHEMY_DATABASE_URL = "mysql+mysqlconnector://root:MaRiAdB123@localhost/teststand"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ORM model
Base = declarative_base()   # Create a base class for declarative class definitions
class SensorData(Base):
    __tablename__ = "versuchsstand_daten"

    id = Column(Integer, primary_key=True, index=True)
    # timestamp = Column(String, default=datetime.datetime.utcnow)
    timestamp = Column(String)
    temperatur = Column(Float)
    druck = Column(Float)

# Create the database tables
Base.metadata.create_all(bind=engine)


#--------------
# FastAPI setup
#--------------

from typing import Optional
# Pydantic model
class SensorDataModel(BaseModel):
    # id: int
    id: Optional[int] = None  # Optional, DB will generate it
    # timestamp: datetime.datetime
    timestamp: str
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
#---------------------
# API Endpoints
#---------------------

@app.get("/")
def root():
    return {
        "message": "Versuchsstand API läuft!",
        "endpoints": {
            "GET /data/": "Hole Sensordaten",
            "POST /data/": "Erstelle neue Sensordaten",
            "WS /ws": "WebSocket für Live-Updates"
        },
        "connected_clients": len(clients)
    }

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
# def create_data(data: SensorDataModel):
#     db: Session = SessionLocal()
def create_data(data: SensorDataModel, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    try:
        db_data = SensorData(
            timestamp=data.timestamp,
            temperatur=data.temperatur,
            druck=data.druck
        )
        db.add(db_data)
        db.commit()
        db.refresh(db_data)

        # Erstelle Response-Dict für WebSocket
        response_data = {
            "id": db_data.id,
            "timestamp": db_data.timestamp,
            "temperatur": db_data.temperatur,
            "druck": db_data.druck
        }

        # Notify connected WebSocket clients about new data
        background_tasks.add_task(broadcast_new_data, response_data)

        return db_data
    finally:
        pass
        # db.close()

# ---------------------
# WebSocket for live dashboard
# ---------------------

# Globale Liste der verbundenen Clients
clients = []

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    clients.append(websocket)
    print(f"Client connected. Total clients: {len(clients)}")
    try:
        while True:
            await asyncio.sleep(10)  # Verbindung am Leben halten
    except Exception as e:
        print(f"Client disconnected: {e}")
    finally:
        if websocket in clients:
            clients.remove(websocket)
            print(f"Client removed. Total clients: {len(clients)}")


async def broadcast_new_data(data_dict: dict):
    """Schickt neue Daten an alle verbundenen WebSocket-Clients"""
    print(f" Broadcasting to {len(clients)} clients: {data_dict}")
    disconnected = []
    for ws in clients:
        try:
            await ws.send_text(json.dumps(data_dict))
        except Exception as e:
            print(f"Error sending to client: {e}")
            disconnected.append(ws)
    
    # Entferne disconnected clients
    for ws in disconnected:
        if ws in clients:
            clients.remove(ws)

############ probiert Fürs Frontend #############
# # Statische Dateien aus "frontend"-Ordner bereitstellen
from fastapi.staticfiles import StaticFiles
app.mount("/frontend", StaticFiles(directory="frontend", html=True), name="frontend")