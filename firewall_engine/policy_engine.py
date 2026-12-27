
from dataclasses import dataclass
from ipaddress import ip_address, ip_network
from typing import Optional


class DuplicateRuleError(ValueError):
    """Raised when a firewall rule ID already exists."""


@dataclass
class FirewallRule:
    rule_id: str
    name: str
    source: str
    destination: str
    protocol: str
    action: str
    destination_port: Optional[int] = None
    priority: int = 100

    def __post_init__(self):
        if not self.rule_id.strip() or not self.name.strip():
            raise ValueError("Rule ID and name cannot be empty.")

        self.source = str(ip_network(self.source, strict=False))
        self.destination = str(ip_network(self.destination, strict=False))
        self.protocol = self.protocol.lower()
        self.action = self.action.upper()

        if self.protocol not in ("tcp", "udp", "icmp", "any"):
            raise ValueError("Unsupported protocol.")

        if self.action not in ("ALLOW", "DENY"):
            raise ValueError("Action must be ALLOW or DENY.")

        if (
            not isinstance(self.priority, int)
            or isinstance(self.priority, bool)
            or self.priority < 0
        ):
            raise ValueError("Priority must be a non-negative integer.")

        if self.destination_port is not None:
            if not isinstance(self.destination_port, int) or isinstance(
                self.destination_port, bool
            ):
                raise ValueError("Destination port must be an integer.")

            if not 1 <= self.destination_port <= 65535:
                raise ValueError("Destination port must be between 1 and 65535.")

        if self.protocol in ("icmp", "any") and self.destination_port is not None:
            raise ValueError("Destination ports are only valid for TCP or UDP rules.")


@dataclass
class SimulatedPacket:
    source_ip: str
    destination_ip: str
    protocol: str
    destination_port: Optional[int] = None

    def __post_init__(self):
        self.source_ip = str(ip_address(self.source_ip))
        self.destination_ip = str(ip_address(self.destination_ip))
        self.protocol = self.protocol.lower()

        if self.protocol not in ("tcp", "udp", "icmp"):
            raise ValueError("Unsupported packet protocol.")

        if self.destination_port is not None:
            if not isinstance(self.destination_port, int) or isinstance(
                self.destination_port, bool
            ):
                raise ValueError("Destination port must be an integer.")

            if not 1 <= self.destination_port <= 65535:
                raise ValueError("Destination port must be between 1 and 65535.")

        if self.protocol == "icmp" and self.destination_port is not None:
            raise ValueError("ICMP packets do not have destination ports.")


class FirewallPolicyEngine:
    """Manage and evaluate ordered firewall rules."""

    def __init__(self, rules=None):
        self.rules = []

        for rule in rules or []:
            self.add_rule(rule)

    def add_rule(self, rule: FirewallRule) -> None:
        """Add a rule while preventing duplicate IDs."""

        if not isinstance(rule, FirewallRule):
            raise TypeError("Expected a FirewallRule instance.")

        if any(existing.rule_id == rule.rule_id for existing in self.rules):
            raise DuplicateRuleError(
                f"Rule ID already exists: {rule.rule_id}"
            )

        self.rules.append(rule)
        self.rules.sort(key=lambda item: item.priority)

    def remove_rule(self, rule_id: str) -> FirewallRule:
        """Remove a rule by ID and return the removed rule."""

        for index, rule in enumerate(self.rules):
            if rule.rule_id == rule_id:
                return self.rules.pop(index)

        raise KeyError(f"Rule not found: {rule_id}")

    def list_rules(self) -> list[FirewallRule]:
        """Return rules in priority order."""

        return list(self.rules)

    def evaluate(self, packet: SimulatedPacket) -> dict:
        """Return the first matching rule's decision."""

        for rule in self.rules:
            if self._matches(rule, packet):
                return {
                    "decision": rule.action,
                    "rule_id": rule.rule_id,
                    "rule_name": rule.name,
                    "reason": f"Matched firewall rule: {rule.name}",
                }

        return {
            "decision": "DENY",
            "rule_id": None,
            "rule_name": "DEFAULT_DENY",
            "reason": "No matching firewall rule. Default-deny policy applied.",
        }

    @staticmethod
    def _matches(rule: FirewallRule, packet: SimulatedPacket) -> bool:
        source_match = ip_address(packet.source_ip) in ip_network(rule.source)
        destination_match = (
            ip_address(packet.destination_ip) in ip_network(rule.destination)
        )

        protocol_match = (
            rule.protocol == "any" or rule.protocol == packet.protocol
        )

        port_match = (
            rule.destination_port is None
            or rule.destination_port == packet.destination_port
        )

        return (
            source_match
            and destination_match
            and protocol_match
            and port_match
        )
