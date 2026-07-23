from datetime import datetime
from datetime import timezone

from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.enums import BookingStatus
from app.enums import UserRole

from app.models.booking import Booking
from app.models.event import Event

from app.schemas.booking import BookingCreate


def create_booking(
    booking_data: BookingCreate,
    current_user,
    db: Session
):

    event = db.query(Event).filter(
        Event.id == booking_data.event_id
    ).first()

    if event is None:

        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    if event.status in [
        "Completed",
        "Cancelled"
    ]:

        raise HTTPException(
            status_code=400,
            detail="Bookings are not allowed for this event"
        )

    if event.available_tickets < booking_data.ticket_count:

        raise HTTPException(
            status_code=400,
            detail="Not enough tickets available"
        )

    total_amount = (
        booking_data.ticket_count
        * event.ticket_price
    )

    booking = Booking(
        attendee_id=current_user.id,
        event_id=event.id,
        ticket_count=booking_data.ticket_count,
        total_amount=total_amount,
        booking_status=BookingStatus.BOOKED.value,
        checked_in=False
    )

    event.available_tickets -= (
        booking_data.ticket_count
    )

    db.add(booking)
    db.commit()
    db.refresh(booking)

    return booking


def get_bookings(
    current_user,
    db: Session
):

    query = db.query(Booking)

    if current_user.role == UserRole.ATTENDEE.value:

        query = query.filter(
            Booking.attendee_id == current_user.id
        )

    return query.all()


def get_booking(
    booking_id: int,
    current_user,
    db: Session
):

    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if booking is None:

        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    if (
        current_user.role == UserRole.ATTENDEE.value
        and booking.attendee_id != current_user.id
    ):

        raise HTTPException(
            status_code=403,
            detail="You can only view your own booking"
        )

    return booking


def update_booking(
    booking_id: int,
    booking_status: BookingStatus,
    current_user,
    db: Session
):

    booking = get_booking(
        booking_id,
        current_user,
        db
    )

    if booking.booking_status == BookingStatus.CANCELLED.value:

        raise HTTPException(
            status_code=400,
            detail="Booking is already cancelled"
        )

    if booking_status == BookingStatus.CANCELLED:

        event = db.query(Event).filter(
            Event.id == booking.event_id
        ).first()

        event.available_tickets += (
            booking.ticket_count
        )

        booking.booking_status = (
            BookingStatus.CANCELLED.value
        )

    else:

        booking.booking_status = (
            booking_status.value
        )

    db.commit()
    db.refresh(booking)

    return booking


def checkin_booking(
    booking_id: int,
    current_user,
    db: Session
):

    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if booking is None:

        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    if (
        current_user.role == UserRole.ATTENDEE.value
        and booking.attendee_id != current_user.id
    ):

        raise HTTPException(
            status_code=403,
            detail="You can only check in your own booking"
        )

    if booking.booking_status == BookingStatus.CANCELLED.value:

        raise HTTPException(
            status_code=400,
            detail="Cancelled booking cannot be checked in"
        )

    if booking.checked_in:

        raise HTTPException(
            status_code=400,
            detail="Booking has already been checked in"
        )

    booking.checked_in = True

    booking.checkin_time = datetime.now(
        timezone.utc
    ).replace(
        tzinfo=None
    )

    db.commit()
    db.refresh(booking)

    return {
        "message": "Check-in successful",
        "booking_id": booking.id,
        "checked_in": True,
        "checkin_time": booking.checkin_time
    }


def get_event_attendees(
    event_id: int,
    current_user,
    db: Session
):

    event = db.query(Event).filter(
        Event.id == event_id
    ).first()

    if event is None:

        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    if (
        current_user.role != UserRole.ADMIN.value
        and event.organizer_id != current_user.id
    ):

        raise HTTPException(
            status_code=403,
            detail="You can only view attendees of your own events"
        )

    return db.query(Booking).filter(
        Booking.event_id == event_id,
        Booking.booking_status != BookingStatus.CANCELLED.value
    ).all()