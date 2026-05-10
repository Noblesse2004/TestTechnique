from datetime import datetime, timezone
from typing import Optional
import uuid

from app.storage.store import events, registrations
from app.schemas.event import EventCreate, EventUpdate


def get_all_events(search: Optional[str] = None, date: Optional[str] = None):
    result = list(events.values())

    if search:
        search_lower = search.lower()
        result = [
            e for e in result
            if search_lower in e["title"].lower() or search_lower in (e["description"] or "").lower()
        ]

    if date:
        result = [e for e in result if e["date"].startswith(date)]

    return result


def get_event_by_id(event_id: str):
    return events.get(event_id)


def create_event(data: EventCreate):
    event_id = str(uuid.uuid4())
    event = {
        "id": event_id,
        "title": data.title,
        "description": data.description,
        "date": data.date.isoformat(),
        "location": data.location,
        "capacity": data.capacity,
        "createdAt": datetime.now(timezone.utc).isoformat(),
    }
    events[event_id] = event
    return event


def update_event(event_id: str, data: EventUpdate):
    event = events.get(event_id)
    if not event:
        return None
    updated = data.model_dump(exclude_unset=True)
    if "date" in updated and updated["date"] is not None:
        updated["date"] = updated["date"].isoformat()
    event.update(updated)
    return event


def delete_event(event_id: str):
    if event_id not in events:
        return False
    del events[event_id]
    # Supprimer les inscriptions liées
    to_delete = [rid for rid, r in registrations.items() if r["eventId"] == event_id]
    for rid in to_delete:
        del registrations[rid]
    return True
