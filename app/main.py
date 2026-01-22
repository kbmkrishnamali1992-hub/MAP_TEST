from fastapi import FastAPI, Depends, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session

from .database import SessionLocal, engine
from . import models, schemas, crud

# Create DB tables
models.Base.metadata.create_all(bind=engine)

# App init
app = FastAPI(title="IoT GPS Tracker")

# Static files
app.mount("/static", StaticFiles(directory="static"), name="static")


# -------------------------------
# Database Dependency
# -------------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# -------------------------------
# Debug Middleware
# -------------------------------
@app.middleware("http")
async def log_requests(request: Request, call_next):
    body = await request.body()
    print("==== INCOMING REQUEST ====")
    print(request.method, request.url)
    print(body.decode() if body else "No Body")
    print("==========================")
    response = await call_next(request)
    return response


# -------------------------------
# POST API (JSON)
# -------------------------------
@app.post("/api/iot")
async def receive_post(
    data: schemas.DeviceDataCreate,
    db: Session = Depends(get_db)
):
    crud.create_data(db, data)
    return {"status": "success"}


# -------------------------------
# GET API (SIM800/SIM7600 style)
# -------------------------------
@app.get("/api/iot")
async def receive_get(
    deviceName: str,
    latitude: float,
    longitude: float,
    date: str,
    time: str,
    main: int,
    battery: int,
    gps: str,
    db: Session = Depends(get_db)
):
    data = schemas.DeviceDataCreate(
        deviceName=deviceName,
        latitude=latitude,
        longitude=longitude,
        date=date,
        time=time,
        main=main,
        battery=battery,
        gps=gps
    )
    crud.create_data(db, data)
    return {"status": "success"}


# -------------------------------
# History API
# -------------------------------
@app.get("/api/history/{device_name}")
async def history(
    device_name: str,
    db: Session = Depends(get_db)
):
    return crud.get_history(db, device_name)


# -------------------------------
# Map UI
# -------------------------------
@app.get("/", response_class=HTMLResponse)
async def home():
    with open("static/map.html", "r", encoding="utf-8") as f:
        return f.read()
