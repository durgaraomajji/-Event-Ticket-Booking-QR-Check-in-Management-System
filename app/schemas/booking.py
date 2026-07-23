from datetime import datetime

from pydantic import BaseModel
from pydantic import Field

from app.enums import BookingStatus


class BookingCreate(BaseModel):

    event_id: int

    ticket_count: int = Field(
        gt=0
    )


class BookingUpdate(BaseModel):

    booking_status: BookingStatus


class BookingResponse(BaseModel):

    id: int
    attendee_id: int
    event_id: int
    ticket_count: int
    total_amount: float
    booking_status: BookingStatus
    checked_in: bool
    checkin_time: datetime | None

    class Config:
        from_attributes = True