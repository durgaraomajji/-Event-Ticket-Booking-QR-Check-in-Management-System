from datetime import datetime
from datetime import timezone

from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.enums import UserRole
from app.models.event import Event
from app.schemas.event import EventCreate
from app.schemas.event import EventUpdate


def create_event(
    event_data: EventCreate,
    current_user,
    db: Session
):

    current_time = datetime.now(
        timezone.utc
    ).replace(
        tzinfo=None
    )

    if event_data.event_date <= current_time:

        raise HTTPException(
            status_code=400,
            detail="Event date must be in the future"
        )

    event = Event(
        event_name=event_data.event_name,
        venue=event_data.venue,
        event_date=event_data.event_date,
        total_tickets=event_data.total_tickets,
        available_tickets=event_data.total_tickets,
        ticket_price=event_data.ticket_price,
        status=event_data.status.value,
        organizer_id=current_user.id
    )

    db.add(event)
    db.commit()
    db.refresh(event)

    return event


def get_events(
    db: Session,
    page: int = 1,
    limit: int = 10,
    search: str | None = None,
    status: str | None = None
):

    query = db.query(Event)

    if search:

        query = query.filter(
            Event.event_name.ilike(
                f"%{search}%"
            )
            |
            Event.venue.ilike(
                f"%{search}%"
            )
        )

    if status:

        query = query.filter(
            Event.status == status
        )

    offset = (
        page - 1
    ) * limit

    return query.offset(
        offset
    ).limit(
        limit
    ).all()


def get_event(
    event_id: int,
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

    return event


def update_event(
    event_id: int,
    event_data: EventUpdate,
    current_user,
    db: Session
):

    event = get_event(
        event_id,
        db
    )

    if (
        current_user.role != UserRole.ADMIN.value
        and event.organizer_id != current_user.id
    ):

        raise HTTPException(
            status_code=403,
            detail="You can only manage your own events"
        )

    update_data = event_data.model_dump(
        exclude_unset=True
    )

    current_time = datetime.now(
        timezone.utc
    ).replace(
        tzinfo=None
    )

    if "event_date" in update_data:

        if update_data["event_date"] <= current_time:

            raise HTTPException(
                status_code=400,
                detail="Event date must be in the future"
            )

    if "total_tickets" in update_data:

        sold_tickets = (
            event.total_tickets
            - event.available_tickets
        )

        if update_data["total_tickets"] < sold_tickets:

            raise HTTPException(
                status_code=400,
                detail="Total tickets cannot be less than sold tickets"
            )

        event.available_tickets = (
            update_data["total_tickets"]
            - sold_tickets
        )

    for key, value in update_data.items():

        if key == "status":

            value = value.value

        setattr(
            event,
            key,
            value
        )

    db.commit()
    db.refresh(event)

    return event


def delete_event(
    event_id: int,
    current_user,
    db: Session
):

    event = get_event(
        event_id,
        db
    )

    if (
        current_user.role != UserRole.ADMIN.value
        and event.organizer_id != current_user.id
    ):

        raise HTTPException(
            status_code=403,
            detail="You can only delete your own events"
        )

    db.delete(event)
    db.commit()

    return {
        "message": "Event deleted successfully"
    }