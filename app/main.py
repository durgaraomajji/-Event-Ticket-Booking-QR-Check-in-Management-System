from fastapi import FastAPI

from app.database import Base
from app.database import engine

from app.models.user import User
from app.models.event import Event
from app.models.booking import Booking

from app.routers import auth
from app.routers import events
from app.routers import bookings


Base.metadata.create_all(
    bind=engine
)


app = FastAPI(
    title="Event Ticket Booking & QR Check-in Management System",
    description="End-to-End Event Ticket Booking and QR Check-in Management API",
    version="1.0.0"
)


app.include_router(
    auth.router
)

app.include_router(
    events.router
)

app.include_router(
    bookings.router
)


@app.get("/")
def root():

    return {
        "message": "Event Ticket Booking API is running successfully"
    }