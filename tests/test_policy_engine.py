
import pytest

from firewall_engine.policy_engine import (
    FirewallRule,
    SimulatedPacket,
    FirewallPolicyEngine,
)


@pytest.fixture
def engine():
    rules = [
        FirewallRule(
            rule_id="FW-001",
            name="LAN-to-DMZ",
            source="192.168.10.0/24",
            destination="192.168.20.2",
            protocol="tcp",
            destination_port=8080,
            action="ALLOW",
            priority=10,
        ),
        FirewallRule(
            rule_id="FW-002",
            name="LAN-to-WAN",
            source="192.168.10.0/24",
            destination="10.10.10.2",
            protocol="tcp",
            destination_port=8080,
            action="ALLOW",
            priority=20,
        ),
    ]

    return FirewallPolicyEngine(rules)


def test_lan_to_dmz_allowed(engine):
    packet = SimulatedPacket(
        "192.168.10.5", "192.168.20.2", "tcp", 8080
    )

    result = engine.evaluate(packet)

    assert result["decision"] == "ALLOW"
    assert result["rule_id"] == "FW-001"


def test_lan_to_wan_allowed(engine):
    packet = SimulatedPacket(
        "192.168.10.5", "10.10.10.2", "tcp", 8080
    )

    result = engine.evaluate(packet)

    assert result["decision"] == "ALLOW"
    assert result["rule_id"] == "FW-002"


def test_ssh_denied_by_default(engine):
    packet = SimulatedPacket(
        "192.168.10.5", "192.168.20.2", "tcp", 22
    )

    result = engine.evaluate(packet)

    assert result["decision"] == "DENY"
    assert result["rule_name"] == "DEFAULT_DENY"


def test_admin_to_dmz_denied(engine):
    packet = SimulatedPacket(
        "192.168.30.5", "192.168.20.2", "tcp", 8080
    )

    result = engine.evaluate(packet)

    assert result["decision"] == "DENY"


def test_wan_to_dmz_denied(engine):
    packet = SimulatedPacket(
        "10.10.10.5", "192.168.20.2", "tcp", 8080
    )

    result = engine.evaluate(packet)

    assert result["decision"] == "DENY"


def test_explicit_deny_rule_takes_priority():
    rules = [
        FirewallRule(
            rule_id="FW-DENY",
            name="Block-SSH",
            source="192.168.10.0/24",
            destination="192.168.20.2",
            protocol="tcp",
            destination_port=22,
            action="DENY",
            priority=1,
        ),
        FirewallRule(
            rule_id="FW-ALLOW",
            name="Allow-LAN",
            source="192.168.10.0/24",
            destination="192.168.20.2",
            protocol="any",
            action="ALLOW",
            priority=10,
        ),
    ]

    engine = FirewallPolicyEngine(rules)
    packet = SimulatedPacket(
        "192.168.10.5", "192.168.20.2", "tcp", 22
    )

    result = engine.evaluate(packet)

    assert result["decision"] == "DENY"
    assert result["rule_id"] == "FW-DENY"


def test_invalid_ip_is_rejected():
    with pytest.raises(ValueError):
        SimulatedPacket("invalid-ip", "192.168.20.2", "tcp", 8080)


def test_invalid_port_is_rejected():
    with pytest.raises(ValueError):
        SimulatedPacket("192.168.10.5", "192.168.20.2", "tcp", 70000)


def test_unsupported_protocol_is_rejected():
    with pytest.raises(ValueError):
        SimulatedPacket("192.168.10.5", "192.168.20.2", "ftp", 21)
