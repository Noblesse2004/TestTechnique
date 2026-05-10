import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.storage import store

client = TestClient(app)

EVENT_PAYLOAD = {
    "title": "Test Event",
    "description": "Un evenement de test",
    "date": "2025-09-15T09:00:00",
    "location": "Paris",
    "capacity": 2,
}

PARTICIPANT_1 = {"firstName": "Ariel", "lastName": "Kabore", "email": "ariel.kabore@gmail.com"}
PARTICIPANT_2 = {"firstName": "Desire", "lastName": "Ouedraogo", "email": "desire.ouedraogo@gmail.com"}
PARTICIPANT_3 = {"firstName": "Stephane", "lastName": "Koura", "email": "stephane.koura@gmail.com"}


@pytest.fixture(autouse=True)
def clear_store():
    store.events.clear()
    store.registrations.clear()
    yield
    store.events.clear()
    store.registrations.clear()


def create_test_event(capacity=2):
    payload = {**EVENT_PAYLOAD, "capacity": capacity}
    response = client.post("/api/events", json=payload)
    assert response.status_code == 201
    return response.json()["id"]


def test_register_success():
    event_id = create_test_event()
    response = client.post(f"/api/events/{event_id}/register", json=PARTICIPANT_1)
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == PARTICIPANT_1["email"]
    assert data["eventId"] == event_id


def test_capacity_reached():
    event_id = create_test_event(capacity=2)
    client.post(f"/api/events/{event_id}/register", json=PARTICIPANT_1)
    client.post(f"/api/events/{event_id}/register", json=PARTICIPANT_2)

    response = client.post(f"/api/events/{event_id}/register", json=PARTICIPANT_3)
    assert response.status_code == 422
    data = response.json()
    assert data["error"] == "CAPACITY_REACHED"


def test_duplicate_email():
    event_id = create_test_event()
    client.post(f"/api/events/{event_id}/register", json=PARTICIPANT_1)

    response = client.post(f"/api/events/{event_id}/register", json=PARTICIPANT_1)
    assert response.status_code == 409
    data = response.json()
    assert data["error"] == "DUPLICATE_EMAIL"


def test_event_not_found():
    response = client.get("/api/events/nonexistent-id")
    assert response.status_code == 404
    assert response.json()["error"] == "NOT_FOUND"


def test_create_event_missing_title():
    payload = {**EVENT_PAYLOAD}
    del payload["title"]
    response = client.post("/api/events", json=payload)
    assert response.status_code == 400


def test_create_event_invalid_capacity():
    payload = {**EVENT_PAYLOAD, "capacity": 0}
    response = client.post("/api/events", json=payload)
    assert response.status_code == 400


def test_delete_event_removes_registrations():
    event_id = create_test_event()
    client.post(f"/api/events/{event_id}/register", json=PARTICIPANT_1)

    client.delete(f"/api/events/{event_id}")
    assert len(store.registrations) == 0
