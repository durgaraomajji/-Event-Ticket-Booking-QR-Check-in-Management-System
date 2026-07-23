from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app.dependencies import get_current_user
from app.dependencies import require_roles

from app.enums import UserRole

from app.schemas.booking import BookingCreate
from app.schemas.booking import BookingResponse
from app.schemas.booking import BookingUpdate

from app.services.booking_service import create_booking
from app.services.booking_service import get_bookings
from app.services.booking_service import get_booking
from app.services.booking_service import update_booking
from app.services.booking_service import checkin_booking
from app.services.booking_service import get_event_attendees


router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"]
)


@router.post(
    "",
    response_model=BookingResponse
)
def create(
    booking: BookingCreate,
    current_user=Depends(
        require_roles(
            UserRole.ATTENDEE.value
        )
    ),
    db: Session = Depends(get_db)
):

    return create_booking(
        booking,
        current_user,
        db
    )


@router.get(
    "",
    response_model=list[BookingResponse]
)
def list_bookings(
    current_user=Depends(
        get_current_user
    ),
    db: Session = Depends(get_db)
):

    return get_bookings(
        current_user,
        db
    )


@router.get(
    "/{booking_id}",
    response_model=BookingResponse
)
def get_single_booking(
    booking_id: int,
    current_user=Depends(
        get_current_user
    ),
    db: Session = Depends(get_db)
):

    return get_booking(
        booking_id,
        current_user,
        db
    )


@router.put(
    "/{booking_id}",
    response_model=BookingResponse
)
def update(
    booking_id: int,
    booking: BookingUpdate,
    current_user=Depends(
        get_current_user
    ),
    db: Session = Depends(get_db)
):

    return update_booking(
        booking_id,
        booking.booking_status,
        current_user,
        db
    )


@router.post(
    "/{booking_id}/checkin"
)
def checkin(
    booking_id: int,
    current_user=Depends(
        require_roles(
            UserRole.ADMIN.value,
            UserRole.ORGANIZER.value
        )
    ),
    db: Session = Depends(get_db)
):

    return checkin_booking(
        booking_id,
        current_user,
        db
    )


@router.get(
    "/events/{event_id}/attendees",
    response_model=list[BookingResponse]
)
def event_attendees(
    event_id: int,
    current_user=Depends(
        require_roles(
            UserRole.ADMIN.value,
            UserRole.ORGANIZER.value
        )
    ),
    db: Session = Depends(get_db)
):

    return get_event_attendees(
        event_id,
        current_user,
        db
    )