
import pytest

from fastapi.testclient import TestClient

from backend.main import app
from backend.routes import firewall
from database.event_store import SQLiteEventStore


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(
        firewall,
        "event_store",
        SQLiteEventStore(tmp_path / "api_events.db"),
    )
    return TestClient(app)


def create_packet(client, **overrides):
    packet = {
        "source_ip": "192.168.10.2",
        "destination_ip": "192.168.20.2",
        "protocol": "tcp",
        "destination_port": 8080,
    }
    packet.update(overrides)

    return client.post(
        "/api/v1/firewall/evaluate",
        json=packet,
    )


def test_event_created_after_packet_evaluation(client):
    response = create_packet(client)

    assert response.status_code == 200

    events = client.get("/api/v1/firewall/events")

    assert events.status_code == 200
    assert len(events.json()) == 1
    assert events.json()[0]["decision"] == "ALLOW"


def test_deny_event_is_recorded(client):
    create_packet(
        client,
        source_ip="192.168.30.2",
        destination_port=22,
    )

    events = client.get(
        "/api/v1/firewall/events",
        params={"decision": "DENY"},
    )

    assert events.status_code == 200
    assert len(events.json()) == 1
    assert events.json()[0]["decision"] == "DENY"


def test_filter_events_by_source_ip(client):
    create_packet(client)
    create_packet(client, source_ip="192.168.30.2")

    response = client.get(
        "/api/v1/firewall/events",
        params={"source_ip": "192.168.30.2"},
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["source_ip"] == "192.168.30.2"


def test_event_pagination(client):
    for _ in range(3):
        create_packet(client)

    response = client.get(
        "/api/v1/firewall/events",
        params={"limit": 2, "offset": 1},
    )

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_invalid_source_ip_rejected(client):
    response = client.get(
        "/api/v1/firewall/events",
        params={"source_ip": "invalid-ip"},
    )

    assert response.status_code == 422


def test_invalid_decision_rejected(client):
    response = client.get(
        "/api/v1/firewall/events",
        params={"decision": "BLOCK"},
    )

    assert response.status_code == 422


def test_invalid_limit_rejected(client):
    response = client.get(
        "/api/v1/firewall/events",
        params={"limit": 0},
    )

    assert response.status_code == 422
