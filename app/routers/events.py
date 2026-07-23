from fastapi import APIRouter
from fastapi import Depends
from fastapi import Query

from sqlalchemy.orm import Session

from app.database import get_db

from app.dependencies import get_current_user
from app.dependencies import require_roles

from app.enums import UserRole

from app.schemas.event import EventCreate
from app.schemas.event import EventResponse
from app.schemas.event import EventUpdate

from app.services.event_service import create_event
from app.services.event_service import get_events
from app.services.event_service import get_event
from app.services.event_service import update_event
from app.services.event_service import delete_event


router = APIRouter(
    prefix="/events",
    tags=["Events"]
)


@router.post(
    "",
    response_model=EventResponse
)
def create(
    event: EventCreate,
    current_user=Depends(
        require_roles(
            UserRole.ADMIN.value,
            UserRole.ORGANIZER.value
        )
    ),
    db: Session = Depends(get_db)
):

    return create_event(
        event,
        current_user,
        db
    )


@router.get(
    "",
    response_model=list[EventResponse]
)
def list_events(
    page: int = Query(
        default=1,
        ge=1
    ),
    limit: int = Query(
        default=10,
        ge=1,
        le=100
    ),
    search: str | None = None,
    status: str | None = None,
    db: Session = Depends(get_db)
):

    return get_events(
        db=db,
        page=page,
        limit=limit,
        search=search,
        status=status
    )


@router.get(
    "/{event_id}",
    response_model=EventResponse
)
def get_single_event(
    event_id: int,
    db: Session = Depends(get_db)
):

    return get_event(
        event_id,
        db
    )


@router.put(
    "/{event_id}",
    response_model=EventResponse
)
def update(
    event_id: int,
    event: EventUpdate,
    current_user=Depends(
        require_roles(
            UserRole.ADMIN.value,
            UserRole.ORGANIZER.value
        )
    ),
    db: Session = Depends(get_db)
):

    return update_event(
        event_id,
        event,
        current_user,
        db
    )


@router.delete(
    "/{event_id}"
)
def delete(
    event_id: int,
    current_user=Depends(
        require_roles(
            UserRole.ADMIN.value,
            UserRole.ORGANIZER.value
        )
    ),
    db: Session = Depends(get_db)
):

    return delete_event(
        event_id,
        current_user,
        db
    )