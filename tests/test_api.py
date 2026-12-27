
from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)

SAMPLE_OUTPUT = """
table inet enterprise_fw {
    chain forward {
        type filter hook forward priority filter; policy drop;
        ct state established,related counter packets 22 bytes 1772 accept
        iifname "fw-lan" oifname "fw-dmz" ip saddr 192.168.10.0/24 ip daddr 192.168.20.2 tcp dport 8080 counter packets 1 bytes 60 accept
        iifname "fw-lan" oifname "fw-wan" ip saddr 192.168.10.0/24 ip daddr 10.10.10.2 tcp dport 8080 counter packets 1 bytes 60 accept
        counter packets 13 bytes 780 log prefix "FW-DROP: " flags all drop
    }
}

table ip enterprise_nat {
    chain postrouting {
        type nat hook postrouting priority srcnat; policy accept;
        oifname "fw-wan" ip saddr 192.168.10.0/24 counter packets 1 bytes 60 masquerade
    }
}
"""


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "online"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_firewall_counters_endpoint(tmp_path, monkeypatch):
    sample_file = tmp_path / "nftables_sample.txt"
    sample_file.write_text(SAMPLE_OUTPUT, encoding="utf-8")

    monkeypatch.setattr(
        "backend.routes.firewall.FIREWALL_OUTPUT",
        sample_file
    )

    response = client.get("/api/v1/firewall/counters")

    assert response.status_code == 200

    counters = response.json()["counters"]

    assert counters["established_related"]["packets"] == 22
    assert counters["lan_to_dmz"]["packets"] == 1
    assert counters["lan_to_wan"]["packets"] == 1
    assert counters["dropped"]["packets"] == 13
    assert counters["nat_masquerade"]["packets"] == 1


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
