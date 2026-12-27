
import pytest
from fastapi.testclient import TestClient

from backend.main import app
from backend.routes import firewall

from firewall_engine.default_policy import build_default_policy


client = TestClient(app)

RULES_ENDPOINT = "/api/v1/firewall/rules"
EVALUATE_ENDPOINT = "/api/v1/firewall/evaluate"


@pytest.fixture(autouse=True)
def reset_policy(monkeypatch):
    monkeypatch.setattr(
        firewall,
        "policy_engine",
        build_default_policy()
    )


def test_list_default_rules():
    response = client.get(RULES_ENDPOINT)

    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]["rule_id"] == "FW-001"
    assert response.json()[1]["rule_id"] == "FW-002"


def test_create_firewall_rule():
    response = client.post(RULES_ENDPOINT, json={
        "rule_id": "FW-003",
        "name": "Allow-DNS",
        "source": "192.168.10.0/24",
        "destination": "192.168.20.2",
        "protocol": "udp",
        "action": "ALLOW",
        "destination_port": 53,
        "priority": 30,
    })

    assert response.status_code == 201
    assert response.json()["rule_id"] == "FW-003"


def test_duplicate_rule_id_rejected():
    rule = {
        "rule_id": "FW-001",
        "name": "Duplicate",
        "source": "192.168.10.0/24",
        "destination": "192.168.20.2",
        "protocol": "tcp",
        "action": "ALLOW",
        "destination_port": 8080,
        "priority": 30,
    }

    response = client.post(RULES_ENDPOINT, json=rule)

    assert response.status_code == 409


def test_delete_firewall_rule():
    response = client.delete(f"{RULES_ENDPOINT}/FW-001")

    assert response.status_code == 200
    assert response.json()["rule_id"] == "FW-001"

    remaining = client.get(RULES_ENDPOINT).json()

    assert len(remaining) == 1
    assert remaining[0]["rule_id"] == "FW-002"


def test_delete_nonexistent_rule():
    response = client.delete(f"{RULES_ENDPOINT}/FW-999")

    assert response.status_code == 404


def test_new_rule_affects_packet_evaluation():
    rule = {
        "rule_id": "FW-003",
        "name": "Allow-DNS",
        "source": "192.168.10.0/24",
        "destination": "192.168.20.2",
        "protocol": "udp",
        "action": "ALLOW",
        "destination_port": 53,
        "priority": 30,
    }

    create_response = client.post(RULES_ENDPOINT, json=rule)
    assert create_response.status_code == 201

    evaluation = client.post(EVALUATE_ENDPOINT, json={
        "source_ip": "192.168.10.5",
        "destination_ip": "192.168.20.2",
        "protocol": "udp",
        "destination_port": 53,
    })

    assert evaluation.status_code == 200
    assert evaluation.json()["decision"] == "ALLOW"
    assert evaluation.json()["rule_id"] == "FW-003"


def test_deleted_rule_changes_packet_evaluation():
    delete_response = client.delete(f"{RULES_ENDPOINT}/FW-001")
    assert delete_response.status_code == 200

    evaluation = client.post(EVALUATE_ENDPOINT, json={
        "source_ip": "192.168.10.5",
        "destination_ip": "192.168.20.2",
        "protocol": "tcp",
        "destination_port": 8080,
    })

    assert evaluation.status_code == 200
    assert evaluation.json()["decision"] == "DENY"


def test_invalid_rule_configuration_rejected():
    response = client.post(RULES_ENDPOINT, json={
        "rule_id": "FW-004",
        "name": "Invalid-Rule",
        "source": "not-an-ip",
        "destination": "192.168.20.2",
        "protocol": "tcp",
        "action": "ALLOW",
        "destination_port": 8080,
        "priority": 40,
    })

    assert response.status_code == 422
