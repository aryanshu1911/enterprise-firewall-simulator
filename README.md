# Enterprise Firewall & Network Infrastructure Security Simulator

A hybrid cybersecurity project that simulates an enterprise network environment and demonstrates network segmentation, firewall enforcement, traffic monitoring and security-policy validation.

## Project Overview

The project uses an isolated Linux network environment to simulate different enterprise network zones and enforce traffic policies using nftables.

A Python-based monitoring component parses firewall rule counters to extract packet and byte statistics. These statistics provide the foundation for a future monitoring dashboard and security-event analysis system.

## Current Implementation

- Isolated Linux network namespaces representing WAN, LAN, DMZ, administration and firewall zones.
- nftables-based stateful packet filtering.
- Default-deny forwarding policy.
- Explicit LAN-to-DMZ TCP port 8080 access rule.
- Python firewall-counter parser.
- Automated unit and integration tests using pytest.

## Technology Stack

| Component | Technology |
|---|---|
| Firewall enforcement | Linux nftables |
| Network simulation | Linux network namespaces |
| Programming language | Python 3.13 |
| Testing | pytest |
| Development environment | Windows 11, Antigravity IDE |
| Firewall environment | Kali Linux |

## Network Security Policy

The simulated firewall currently implements:

1. Established and related connections are permitted.
2. LAN-to-DMZ TCP traffic on port 8080 is explicitly permitted.
3. Other forwarded traffic is dropped by the default-deny policy.

The firewall rules are applied inside the dedicated `fw` network namespace, not the Kali root network namespace.

## Testing

The Python firewall parser currently has:
- 8 unit tests.
- 1 integration test using captured nftables output from Kali Linux.

All 9 tests passed during the initial verification.

## Project Structure

```text
enterprise-firewall-simulator/
├── backend/
├── dashboard/
├── database/
├── detection/
├── docs/
├── firewall_engine/
├── network/
├── tests/
├── requirements.txt
└── README.md
```

## Planned Development

The following components are planned and have not yet been implemented:

- FastAPI backend and API endpoints.
- Supabase PostgreSQL event storage.
- Firewall monitoring dashboard.
- Security-event detection and analysis.
- Historical traffic analytics.
- Additional firewall-policy testing and validation.

## Security and Isolation

The project is designed to operate in an isolated VirtualBox/Kali Linux lab.

Project firewall rules are restricted to the dedicated firewall network namespace. Windows Defender Firewall is not modified, and the project does not intentionally scan or interfere with the host's real network.

## Project Status

**Phase 1 — Network simulation and basic firewall enforcement:** Implemented.

**Phase 2 — Backend, database and monitoring:** Pending.