from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey, String
from datetime import datetime
from .database import Base


class Device(Base):
    __tablename__ = "devices"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    location = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

class Measurement(Base):
    __tablename__ = "measurements"

    id = Column(Integer, primary_key=True, index=True)
    device_id = Column(Integer, ForeignKey("devices.id"))
    timestamp = Column(DateTime, default=datetime.utcnow)

    pm25 = Column(Float)
    pm10 = Column(Float)
    co2 = Column(Float)
    no2 = Column(Float)

    temperature = Column(Float)
    humidity = Column(Float)

    air_quality = Column(String)