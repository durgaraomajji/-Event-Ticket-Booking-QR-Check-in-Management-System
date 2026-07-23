from datetime import datetime

from pydantic import BaseModel
from pydantic import Field

from app.enums import EventStatus


class EventCreate(BaseModel):

    event_name: str = Field(
        min_length=2,
        max_length=150
    )

    venue: str = Field(
        min_length=2,
        max_length=200
    )

    event_date: datetime

    total_tickets: int = Field(
        gt=0
    )

    ticket_price: float = Field(
        gt=0
    )

    status: EventStatus = EventStatus.UPCOMING


class EventUpdate(BaseModel):

    event_name: str | None = Field(
        default=None,
        min_length=2,
        max_length=150
    )

    venue: str | None = Field(
        default=None,
        min_length=2,
        max_length=200
    )

    event_date: datetime | None = None

    total_tickets: int | None = Field(
        default=None,
        gt=0
    )

    ticket_price: float | None = Field(
        default=None,
        gt=0
    )

    status: EventStatus | None = None


class EventResponse(BaseModel):

    id: int
    event_name: str
    venue: str
    event_date: datetime
    total_tickets: int
    available_tickets: int
    ticket_price: float
    status: EventStatus
    organizer_id: int

    class Config:
        from_attributes = True