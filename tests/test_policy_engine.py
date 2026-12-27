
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
    packet = SimulatedPacket("192.168.10.5", "192.168.20.2", "tcp", 8080)
    result = engine.evaluate(packet)

    assert result["decision"] == "ALLOW"
    assert result["rule_id"] == "FW-001"


def test_lan_to_wan_allowed(engine):
    packet = SimulatedPacket("192.168.10.5", "10.10.10.2", "tcp", 8080)
    result = engine.evaluate(packet)

    assert result["decision"] == "ALLOW"
    assert result["rule_id"] == "FW-002"


def test_ssh_denied_by_default(engine):
    packet = SimulatedPacket("192.168.10.5", "192.168.20.2", "tcp", 22)
    result = engine.evaluate(packet)

    assert result["decision"] == "DENY"
    assert result["rule_name"] == "DEFAULT_DENY"


def test_admin_to_dmz_denied(engine):
    packet = SimulatedPacket("192.168.30.5", "192.168.20.2", "tcp", 8080)
    assert engine.evaluate(packet)["decision"] == "DENY"


def test_wan_to_dmz_denied(engine):
    packet = SimulatedPacket("10.10.10.5", "192.168.20.2", "tcp", 8080)
    assert engine.evaluate(packet)["decision"] == "DENY"


def test_explicit_deny_rule_takes_priority():
    rules = [
        FirewallRule(
            "FW-DENY", "Block-SSH", "192.168.10.0/24",
            "192.168.20.2", "tcp", "DENY", 22, 1
        ),
        FirewallRule(
            "FW-ALLOW", "Allow-LAN", "192.168.10.0/24",
            "192.168.20.2", "any", "ALLOW", priority=10
        ),
    ]

    engine = FirewallPolicyEngine(rules)
    packet = SimulatedPacket("192.168.10.5", "192.168.20.2", "tcp", 22)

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


def test_list_rules_returns_priority_order(engine):
    rules = engine.list_rules()

    assert [rule.rule_id for rule in rules] == ["FW-001", "FW-002"]


def test_add_rule(engine):
    rule = FirewallRule(
        "FW-003", "Allow-DNS", "192.168.10.0/24",
        "192.168.20.2", "udp", "ALLOW", 53, 30
    )

    engine.add_rule(rule)

    assert len(engine.list_rules()) == 3
    assert engine.list_rules()[-1].rule_id == "FW-003"


def test_duplicate_rule_id_rejected(engine):
    duplicate = FirewallRule(
        "FW-001", "Duplicate", "192.168.10.0/24",
        "192.168.20.2", "tcp", "ALLOW", 8080
    )

    with pytest.raises(ValueError, match="already exists"):
        engine.add_rule(duplicate)


def test_remove_rule(engine):
    removed = engine.remove_rule("FW-001")

    assert removed.rule_id == "FW-001"
    assert [rule.rule_id for rule in engine.list_rules()] == ["FW-002"]


def test_remove_nonexistent_rule(engine):
    with pytest.raises(KeyError, match="Rule not found"):
        engine.remove_rule("FW-999")


def test_invalid_priority_rejected():
    with pytest.raises(ValueError, match="Priority"):
        FirewallRule(
            "FW-004", "Invalid", "192.168.10.0/24",
            "192.168.20.2", "tcp", "ALLOW", 8080, -1
        )


def test_empty_rule_id_rejected():
    with pytest.raises(ValueError, match="cannot be empty"):
        FirewallRule(
            "", "Invalid", "192.168.10.0/24",
            "192.168.20.2", "tcp", "ALLOW", 8080
        )


def test_non_rule_object_rejected(engine):
    with pytest.raises(TypeError):
        engine.add_rule("not a firewall rule")
