# System Architecture

## 1. Overview

The Enterprise Firewall & Network Infrastructure Security Simulator uses a hybrid architecture combining Linux-based firewall enforcement with Python-based monitoring and analysis.

The system is designed to simulate an enterprise network with multiple security zones and demonstrate controlled communication between them.

## 2. Architecture Components

### 2.1 Network Simulation Layer

Implemented using Linux network namespaces in Kali Linux.

The following namespaces represent the simulated network zones:

- `wan` — External network simulation.
- `lan` — Internal enterprise network.
- `dmz` — Demilitarized zone hosting services.
- `admin` — Administrative network.
- `fw` — Central firewall responsible for traffic filtering.

### 2.2 Firewall Enforcement Layer

Implemented using Linux nftables inside the dedicated `fw` namespace.

Responsibilities:

- Inspect forwarded network traffic.
- Permit explicitly authorized traffic.
- Allow established and related connections.
- Drop unauthorized forwarded traffic.
- Maintain packet and byte counters for firewall rules.

### 2.3 Monitoring and Parsing Layer

Implemented in Python.

The `FirewallReader` component reads nftables command output and extracts:

- Established/related traffic counters.
- Authorized LAN-to-DMZ traffic counters.
- Dropped traffic counters.

It also supports timestamped counter snapshots.

### 2.4 Backend Layer — Planned

A FastAPI application will provide an interface between firewall monitoring, event storage and the dashboard.

This component has not yet been implemented.

### 2.5 Database Layer — Planned

Supabase PostgreSQL is the proposed database for storing firewall monitoring data and historical events.

Database integration is pending.

### 2.6 Dashboard Layer — Planned

A Streamlit dashboard is planned to present firewall statistics, traffic trends and security events.

## 3. Data Flow

The intended monitoring workflow is:

1. Network traffic enters the simulated firewall.
2. nftables evaluates traffic against configured policies.
3. Firewall rules update their packet and byte counters.
4. The Python monitoring component retrieves and parses firewall statistics.
5. The backend will process monitoring snapshots.
6. The database will store historical monitoring records.
7. The dashboard will display relevant statistics and trends.

Steps 1–4 form the current implementation foundation. Steps 5–7 are planned.

## 4. Isolation Design

The firewall operates inside the dedicated `fw` network namespace.

The Kali root namespace is used for VM management connectivity and is not used to enforce the project's firewall rules.

IPv4 forwarding is enabled inside the `fw` namespace only. Root namespace forwarding remains disabled.

The project is designed to avoid modifying Windows Defender Firewall or interfering with the host's ordinary network traffic.

## 5. Current Implementation Status

| Component | Status |
|---|---|
| Network namespaces | Implemented |
| nftables firewall | Implemented |
| Basic traffic validation | Implemented |
| Python counter parser | Implemented |
| Parser unit tests | Passed |
| Real-output parser integration test | Passed |
| FastAPI backend | Pending |
| PostgreSQL integration | Pending |
| Streamlit dashboard | Pending |
| Security detection engine | Pending |