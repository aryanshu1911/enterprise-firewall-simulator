
import pytest

from firewall_engine.firewall_reader import (
    FirewallReader,
    FirewallParseError,
)


SAMPLE_OUTPUT = """
table inet enterprise_fw {
    chain forward {
        type filter hook forward priority filter; policy drop;

        ct state established,related counter packets 9 bytes 714 accept

        iifname "fw-lan" oifname "fw-dmz"
        ip saddr 192.168.10.0/24 ip daddr 192.168.20.2
        tcp dport 8080 counter packets 1 bytes 60 accept

        counter packets 8 bytes 480
        log prefix "FW-DROP: " flags all drop
    }
}
"""


@pytest.fixture
def reader():
    return FirewallReader()


def test_parse_all_counters(reader):
    result = reader.parse_counters(SAMPLE_OUTPUT)

    assert result["established_related"] == {
        "packets": 9, "bytes": 714
    }
    assert result["lan_to_dmz"] == {
        "packets": 1, "bytes": 60
    }
    assert result["dropped"] == {
        "packets": 8, "bytes": 480
    }


def test_zero_counters_are_valid(reader):
    output = SAMPLE_OUTPUT.replace(
        "packets 8 bytes 480", "packets 0 bytes 0"
    )

    result = reader.parse_counters(output)

    assert result["dropped"] == {
        "packets": 0, "bytes": 0
    }


def test_missing_rule_raises_error(reader):
    output = SAMPLE_OUTPUT.replace(
        'log prefix "FW-DROP: " flags all drop', "drop"
    )

    with pytest.raises(FirewallParseError, match="dropped"):
        reader.parse_counters(output)


def test_empty_output_raises_error(reader):
    with pytest.raises(FirewallParseError):
        reader.parse_counters("")


def test_invalid_input_raises_error(reader):
    with pytest.raises(FirewallParseError):
        reader.parse_counters(None)


def test_multiline_output_is_supported(reader):
    result = reader.parse_counters(SAMPLE_OUTPUT)

    assert result["lan_to_dmz"]["packets"] == 1


def test_snapshot_contains_timestamp(reader):
    snapshot = reader.get_snapshot(SAMPLE_OUTPUT)

    assert "timestamp" in snapshot
    assert "counters" in snapshot
    assert snapshot["counters"]["dropped"]["packets"] == 8


def test_unrelated_counter_does_not_replace_expected_rule(reader):
    output = SAMPLE_OUTPUT.replace(
        'iifname "fw-lan" oifname "fw-dmz"',
        'iifname "fw-admin" oifname "fw-dmz"',
    )

    with pytest.raises(FirewallParseError, match="lan_to_dmz"):
        reader.parse_counters(output)
