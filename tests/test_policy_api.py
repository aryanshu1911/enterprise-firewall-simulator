
import pytest
from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)

ENDPOINT = "/api/v1/firewall/evaluate"


def test_lan_to_dmz_allowed():
    response = client.post(ENDPOINT, json={
        "source_ip": "192.168.10.5",
        "destination_ip": "192.168.20.2",
        "protocol": "tcp",
        "destination_port": 8080,
    })

    assert response.status_code == 200
    assert response.json()["decision"] == "ALLOW"
    assert response.json()["rule_id"] == "FW-001"


def test_lan_to_wan_allowed():
    response = client.post(ENDPOINT, json={
        "source_ip": "192.168.10.5",
        "destination_ip": "10.10.10.2",
        "protocol": "tcp",
        "destination_port": 8080,
    })

    assert response.status_code == 200
    assert response.json()["decision"] == "ALLOW"
    assert response.json()["rule_id"] == "FW-002"


def test_ssh_denied():
    response = client.post(ENDPOINT, json={
        "source_ip": "192.168.10.5",
        "destination_ip": "192.168.20.2",
        "protocol": "tcp",
        "destination_port": 22,
    })

    assert response.status_code == 200
    assert response.json()["decision"] == "DENY"
    assert response.json()["rule_name"] == "DEFAULT_DENY"


def test_admin_to_dmz_denied():
    response = client.post(ENDPOINT, json={
        "source_ip": "192.168.30.5",
        "destination_ip": "192.168.20.2",
        "protocol": "tcp",
        "destination_port": 8080,
    })

    assert response.status_code == 200
    assert response.json()["decision"] == "DENY"


def test_invalid_ip_rejected():
    response = client.post(ENDPOINT, json={
        "source_ip": "invalid-ip",
        "destination_ip": "192.168.20.2",
        "protocol": "tcp",
        "destination_port": 8080,
    })

    assert response.status_code == 422


def test_invalid_protocol_rejected():
    response = client.post(ENDPOINT, json={
        "source_ip": "192.168.10.5",
        "destination_ip": "192.168.20.2",
        "protocol": "ftp",
        "destination_port": 21,
    })

    assert response.status_code == 422


def test_invalid_port_rejected():
    response = client.post(ENDPOINT, json={
        "source_ip": "192.168.10.5",
        "destination_ip": "192.168.20.2",
        "protocol": "tcp",
        "destination_port": 70000,
    })

    assert response.status_code == 422


def test_unexpected_field_rejected():
    response = client.post(ENDPOINT, json={
        "source_ip": "192.168.10.5",
        "destination_ip": "192.168.20.2",
        "protocol": "tcp",
        "destination_port": 8080,
        "unexpected": "value",
    })

    assert response.status_code == 422
