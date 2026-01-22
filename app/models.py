from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from .database import Base


class DeviceData(Base):
    __tablename__ = "device_data"

    id = Column(Integer, primary_key=True, index=True)
    device_name = Column(String, index=True, nullable=False)

    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)

    # Keeping date/time as STRING (recommended for SIM modules)
    date = Column(String, nullable=False)
    time = Column(String, nullable=False)

    main = Column(Integer, nullable=False)
    battery = Column(Integer, nullable=False)
    gps = Column(String, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
