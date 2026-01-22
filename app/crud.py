from sqlalchemy.orm import Session
from . import models, schemas


# -------------------------------
# Create new device data
# -------------------------------
def create_data(db: Session, data: schemas.DeviceDataCreate):
    db_data = models.DeviceData(
        device_name=data.deviceName,
        latitude=data.latitude,
        longitude=data.longitude,
        date=data.date,
        time=data.time,
        main=data.main,
        battery=data.battery,
        gps=data.gps,
    )
    db.add(db_data)
    db.commit()
    db.refresh(db_data)
    return db_data


# -------------------------------
# Get history by device name
# -------------------------------
def get_history(db: Session, device_name: str):
    return (
        db.query(models.DeviceData)
        .filter(models.DeviceData.device_name == device_name)
        .order_by(models.DeviceData.created_at.asc())
        .all()
    )
