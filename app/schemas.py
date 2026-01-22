from pydantic import BaseModel


class DeviceDataCreate(BaseModel):
    deviceName: str
    latitude: float
    longitude: float
    date: str
    time: str
    main: int
    battery: int
    gps: str

    class Config:
        from_attributes = True
