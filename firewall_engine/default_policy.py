
from firewall_engine.policy_engine import (
    FirewallRule,
    FirewallPolicyEngine,
)


def build_default_policy() -> FirewallPolicyEngine:
    """Build the default enterprise firewall ACL policy."""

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
