from pydantic import BaseModel
from datetime import datetime


class MeasurementCreate(BaseModel):
    device_id: int
    pm25: float
    pm10: float
    co2: float
    no2: float
    temperature: float
    humidity: float


class MeasurementResponse(BaseModel):
    id: int
    device_id: int
    timestamp: datetime
    pm25: float
    pm10: float
    co2: float
    no2: float
    temperature: float
    humidity: float
    air_quality: str

    class Config:
        from_attributes = True