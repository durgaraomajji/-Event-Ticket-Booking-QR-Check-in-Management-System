from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Float
from sqlalchemy import String
from sqlalchemy import Boolean
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Booking(Base):

    __tablename__ = "bookings"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    attendee_id = Column(
        Integer,
        ForeignKey(
            "users.id"
        ),
        nullable=False
    )

    event_id = Column(
        Integer,
        ForeignKey(
            "events.id"
        ),
        nullable=False
    )

    ticket_count = Column(
        Integer,
        nullable=False
    )

    total_amount = Column(
        Float,
        nullable=False
    )

    booking_status = Column(
        String(20),
        nullable=False
    )

    checked_in = Column(
        Boolean,
        nullable=False,
        default=False
    )

    checkin_time = Column(
        DateTime,
        nullable=True
    )

    attendee = relationship(
        "User",
        back_populates="bookings"
    )

    event = relationship(
        "Event",
        back_populates="bookings"
    )