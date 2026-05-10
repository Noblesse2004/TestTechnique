from fastapi import APIRouter, HTTPException, Query
from typing import Optional

from app.schemas.event import EventCreate, EventUpdate, EventResponse
from app.schemas.registration import RegistrationCreate, RegistrationResponse
from app.services import event_service, registration_service

router = APIRouter()


@router.get("/events", response_model=list[EventResponse])
def list_events(
    search: Optional[str] = Query(None),
    date: Optional[str] = Query(None),
):
    return event_service.get_all_events(search=search, date=date)


@router.post("/events", response_model=EventResponse, status_code=201)
def create_event(data: EventCreate):
    return event_service.create_event(data)


@router.get("/events/{event_id}", response_model=EventResponse)
def get_event(event_id: str):
    event = event_service.get_event_by_id(event_id)
    if not event:
        raise HTTPException(status_code=404, detail={"error": "NOT_FOUND", "message": "Cet evenement n'existe pas."})
    return event


@router.put("/events/{event_id}", response_model=EventResponse)
def update_event(event_id: str, data: EventUpdate):
    event = event_service.update_event(event_id, data)
    if not event:
        raise HTTPException(status_code=404, detail={"error": "NOT_FOUND", "message": "Cet evenement n'existe pas."})
    return event


@router.delete("/events/{event_id}", status_code=200)
def delete_event(event_id: str):
    deleted = event_service.delete_event(event_id)
    if not deleted:
        raise HTTPException(status_code=404, detail={"error": "NOT_FOUND", "message": "Cet evenement n'existe pas."})
    return {"message": "Evenement supprime avec succes."}


@router.post("/events/{event_id}/register", response_model=RegistrationResponse, status_code=201)
def register_participant(event_id: str, data: RegistrationCreate):
    event = event_service.get_event_by_id(event_id)
    if not event:
        raise HTTPException(status_code=404, detail={"error": "NOT_FOUND", "message": "Cet evenement n'existe pas."})
    return registration_service.register(event_id, event, data)


@router.get("/events/{event_id}/registrations", response_model=list[RegistrationResponse])
def list_registrations(event_id: str):
    event = event_service.get_event_by_id(event_id)
    if not event:
        raise HTTPException(status_code=404, detail={"error": "NOT_FOUND", "message": "Cet evenement n'existe pas."})
    return registration_service.get_registrations_for_event(event_id)
