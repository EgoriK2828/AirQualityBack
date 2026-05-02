from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import schemas, crud
from ..database import get_db

router = APIRouter(prefix="/measurements", tags=["measurements"])


@router.post("/", response_model=schemas.MeasurementResponse)
def create_measurement(
    measurement: schemas.MeasurementCreate,
    db: Session = Depends(get_db)
):
    return crud.create_measurement(db, measurement)


@router.get("/", response_model=list[schemas.MeasurementResponse])
def read_measurements(
    device_id: int = None,
    db: Session = Depends(get_db)
):
    return crud.get_measurements(db, device_id)