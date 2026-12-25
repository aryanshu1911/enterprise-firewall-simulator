
from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "online"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_firewall_counters_endpoint(tmp_path, monkeypatch):
    sample_output = """
    table inet enterprise_fw {
        chain forward {
            type filter hook forward priority filter; policy drop;
            ct state established,related counter packets 9 bytes 714 accept
            iifname "fw-lan" oifname "fw-dmz" ip saddr 192.168.10.0/24 ip daddr 192.168.20.2 tcp dport 8080 counter packets 1 bytes 60 accept
            counter packets 8 bytes 480 log prefix "FW-DROP: " flags all drop
        }
    }
    """

    sample_file = tmp_path / "nftables_sample.txt"
    sample_file.write_text(sample_output, encoding="utf-8")

    monkeypatch.setattr(
        "backend.routes.firewall.FIREWALL_OUTPUT",
        sample_file
    )

    response = client.get("/api/v1/firewall/counters")

    assert response.status_code == 200

    data = response.json()["counters"]

    assert data["established_related"]["packets"] == 9
    assert data["lan_to_dmz"]["packets"] == 1
    assert data["dropped"]["packets"] == 8


def test_missing_firewall_file(tmp_path, monkeypatch):
    missing_file = tmp_path / "missing.txt"

    monkeypatch.setattr(
        "backend.routes.firewall.FIREWALL_OUTPUT",
        missing_file
    )

    response = client.get("/api/v1/firewall/counters")

    assert response.status_code == 404


def test_invalid_firewall_output(tmp_path, monkeypatch):
    invalid_file = tmp_path / "invalid.txt"
    invalid_file.write_text("invalid firewall data", encoding="utf-8")

    monkeypatch.setattr(
        "backend.routes.firewall.FIREWALL_OUTPUT",
        invalid_file
    )

    response = client.get("/api/v1/firewall/counters")

    assert response.status_code == 422
