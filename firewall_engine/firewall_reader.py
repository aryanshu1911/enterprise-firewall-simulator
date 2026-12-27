
import re
from datetime import datetime, timezone


class FirewallParseError(ValueError):
    """Raised when nftables output is invalid or incomplete."""


class FirewallReader:
    """Parse enterprise firewall nftables counters."""

    PATTERNS = {
        "established_related": (
            r"ct state established,related\s+"
            r"counter packets (\d+) bytes (\d+)\s+accept"
        ),
        "lan_to_dmz": (
            r'iifname "fw-lan"\s+oifname "fw-dmz"\s+'
            r'ip saddr 192\.168\.10\.0/24\s+'
            r'ip daddr 192\.168\.20\.2\s+'
            r'tcp dport 8080\s+counter packets (\d+) bytes (\d+)\s+accept'
        ),
        "lan_to_wan": (
            r'iifname "fw-lan"\s+oifname "fw-wan"\s+'
            r'ip saddr 192\.168\.10\.0/24\s+'
            r'ip daddr 10\.10\.10\.2\s+'
            r'tcp dport 8080\s+counter packets (\d+) bytes (\d+)\s+accept'
        ),
        "dropped": (
            r'counter packets (\d+) bytes (\d+)\s+'
            r'log prefix "FW-DROP: "\s+flags all drop'
        ),
        "nat_masquerade": (
            r'oifname "fw-wan"\s+'
            r'ip saddr 192\.168\.10\.0/24\s+'
            r'counter packets (\d+) bytes (\d+)\s+masquerade'
        ),
    }

    def parse_counters(self, raw_output: str) -> dict:
        """Extract all expected firewall counters."""

        if not isinstance(raw_output, str) or not raw_output.strip():
            raise FirewallParseError("Firewall output is empty or invalid.")

        counters = {}
        missing_rules = []

        for rule_name, pattern in self.PATTERNS.items():
            match = re.search(pattern, raw_output)

            if not match:
                missing_rules.append(rule_name)
                continue

            counters[rule_name] = {
                "packets": int(match.group(1)),
                "bytes": int(match.group(2)),
            }

        if missing_rules:
            raise FirewallParseError(
                f"Missing or unrecognized firewall rules: "
                f"{', '.join(missing_rules)}"
            )

        return counters

    def get_snapshot(self, raw_output: str) -> dict:
        """Return a timestamped firewall counter snapshot."""

        return {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "counters": self.parse_counters(raw_output),
        }
