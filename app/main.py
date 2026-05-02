from fastapi import FastAPI
from .database import Base, engine
from .routers import measurements

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Air Monitoring API")

app.include_router(measurements.router)