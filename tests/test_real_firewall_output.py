
from firewall_engine.firewall_reader import FirewallReader


def test_parse_actual_kali_firewall_output():
    raw_output = """
    table inet enterprise_fw {
        chain input {
            type filter hook input priority filter; policy accept;
        }

        chain forward {
            type filter hook forward priority filter; policy drop;
            ct state established,related counter packets 22 bytes 1772 accept
            iifname "fw-lan" oifname "fw-dmz" ip saddr 192.168.10.0/24 ip daddr 192.168.20.2 tcp dport 8080 counter packets 1 bytes 60 accept
            iifname "fw-lan" oifname "fw-wan" ip saddr 192.168.10.0/24 ip daddr 10.10.10.2 tcp dport 8080 counter packets 1 bytes 60 accept
            counter packets 13 bytes 780 log prefix "FW-DROP: " flags all drop
        }

        chain output {
            type filter hook output priority filter; policy accept;
        }
    }

    table ip enterprise_nat {
        chain postrouting {
            type nat hook postrouting priority srcnat; policy accept;
            oifname "fw-wan" ip saddr 192.168.10.0/24 counter packets 1 bytes 60 masquerade
        }
    }
    """

    reader = FirewallReader()
    result = reader.parse_counters(raw_output)

    assert result == {
        "established_related": {"packets": 22, "bytes": 1772},
        "lan_to_dmz": {"packets": 1, "bytes": 60},
        "lan_to_wan": {"packets": 1, "bytes": 60},
        "dropped": {"packets": 13, "bytes": 780},
        "nat_masquerade": {"packets": 1, "bytes": 60},
    }
