# Enterprise Firewall & Network Infrastructure Security Simulator

A cybersecurity project that simulates an enterprise network environment and demonstrates network segmentation, firewall enforcement, access-control policies and traffic monitoring.

## Project Overview

The project combines isolated Linux network namespaces and nftables with a Python-based policy engine and FastAPI backend to simulate and monitor enterprise firewall operations.

## Implemented Features

- Isolated network zones: WAN, LAN, DMZ, ADMIN and FW.
- nftables-based stateful packet filtering with a default-deny policy.
- Python firewall policy engine with priority-based rule evaluation.
- Dynamic firewall rule management through REST APIs.
- Packet evaluation with ALLOW/DENY decisions.
- SQLite-based persistent traffic event logging.
- Traffic history API with filtering and pagination.
- Automated testing using pytest.

## Technology Stack

| Component | Technology |
|---|---|
| Language | Python 3.13 |
| Backend | FastAPI, Pydantic |
| Database | SQLite |
| Firewall | Linux nftables |
| Network Simulation | Linux network namespaces |
| Testing | pytest |

## Network Security Policy

The simulated firewall implements stateful packet filtering, explicit LAN-to-DMZ and LAN-to-WAN TCP port 8080 access rules, NAT and a default-deny forwarding policy.

The nftables rules operate inside a dedicated firewall namespace, isolated from the host network.

## Project Structure

```text
enterprise-firewall-simulator/
├── backend/
├── dashboard/
├── data/
├── database/
├── detection/
├── docs/
├── firewall_engine/
├── network/
├── tests/
├── requirements.txt
└── README.md
```

## Testing

**72 automated tests passing.**

Run the test suite:

```bash
python -m pytest -v
```

## Planned Development

- React and TypeScript monitoring dashboard.
- Traffic analytics and anomaly detection.
- Authentication and role-based access control.
- Live nftables integration.
- PostgreSQL/Supabase migration.
- Docker-based deployment.

## Security & Isolation

The network simulation runs inside an isolated Kali Linux environment using VirtualBox. Project firewall rules are restricted to the dedicated firewall namespace. Windows Defender Firewall and the host's actual network configuration are not modified.

## Project Status

**Backend foundation and network simulation implemented. Dashboard, detection capabilities and production deployment are under development.**