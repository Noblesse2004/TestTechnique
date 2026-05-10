from datetime import datetime, timezone
from fastapi import HTTPException
import uuid

from app.storage.store import registrations
from app.schemas.registration import RegistrationCreate


def get_registrations_for_event(event_id: str):
    return [r for r in registrations.values() if r["eventId"] == event_id]


def register(event_id: str, event: dict, data: RegistrationCreate):
    event_registrations = get_registrations_for_event(event_id)

    if len(event_registrations) >= event["capacity"]:
        raise HTTPException(
            status_code=422,
            detail={"error": "CAPACITY_REACHED", "message": "Cet evenement est complet."},
        )

    email_exists = any(r["email"] == data.email for r in event_registrations)
    if email_exists:
        raise HTTPException(
            status_code=409,
            detail={"error": "DUPLICATE_EMAIL", "message": "Cette adresse email est deja enregistree pour cet evenement."},
        )

    registration_id = str(uuid.uuid4())
    registration = {
        "id": registration_id,
        "eventId": event_id,
        "firstName": data.firstName,
        "lastName": data.lastName,
        "email": data.email,
        "registeredAt": datetime.now(timezone.utc).isoformat(),
    }
    registrations[registration_id] = registration
    return registration


def delete_registration(registration_id: str):
    if registration_id not in registrations:
        return False
    del registrations[registration_id]
    return True
