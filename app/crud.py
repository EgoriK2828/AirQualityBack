from sqlalchemy.orm import Session
from . import models, schemas
from .services import calculate_air_quality


def create_measurement(db: Session, data: schemas.MeasurementCreate):
    air_quality = calculate_air_quality(data.pm25)

    measurement = models.Measurement(
        device_id=data.device_id,
        pm25=data.pm25,
        pm10=data.pm10,
        co2=data.co2,
        no2=data.no2,
        temperature=data.temperature,
        humidity=data.humidity,
        air_quality=air_quality
    )

    db.add(measurement)
    db.commit()
    db.refresh(measurement)
    return measurement


def get_measurements(db: Session, device_id: int = None):
    query = db.query(models.Measurement)

    if device_id:
        query = query.filter(models.Measurement.device_id == device_id)

    return query.all()