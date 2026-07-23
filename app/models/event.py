from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Event(Base):

    __tablename__ = "events"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    event_name = Column(
        String(150),
        nullable=False
    )

    venue = Column(
        String(200),
        nullable=False
    )

    event_date = Column(
        DateTime,
        nullable=False
    )

    total_tickets = Column(
        Integer,
        nullable=False
    )

    available_tickets = Column(
        Integer,
        nullable=False
    )

    ticket_price = Column(
        Float,
        nullable=False
    )

    status = Column(
        String(20),
        nullable=False
    )

    organizer_id = Column(
        Integer,
        ForeignKey(
            "users.id"
        ),
        nullable=False
    )

    organizer = relationship(
        "User",
        back_populates="events"
    )

    bookings = relationship(
        "Booking",
        back_populates="event"
    )