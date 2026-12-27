# 🛡️ Enterprise Firewall & Network Infrastructure Security Simulator

\<p align="center">
&#x20; \<strong>A Full-Stack Enterprise Network Security & Firewall Monitoring Platform\</strong>
&#x20; \<br/>
&#x20; Simulating network segmentation, firewall enforcement, access-control policies and traffic monitoring in an isolated environment.
\</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=black" />
  <img src="https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white" />
  <img src="https://img.shields.io/badge/Linux-Firewall-FCC624?logo=linux&logoColor=black" />
</p>

---

## 🔍 Overview

**Enterprise Firewall Simulator** is a full-stack cybersecurity project that simulates enterprise network segmentation, firewall enforcement, and traffic control. It integrates an isolated Linux networking lab, nftables, Python policy engine, FastAPI backend, and React dashboard to demonstrate practical firewall management and network security.

## ⚡ Key Features

### 🔐 Network Security & Firewall

- Isolated Linux network namespaces with five zones: WAN, LAN, DMZ, ADMIN and FW.
- Stateful nftables filtering with default-deny policies.
- NAT masquerading and access-control enforcement.
- Priority-based rules and packet-level ALLOW/DENY evaluation.

### ⚙️ Backend & API

- FastAPI REST API with Pydantic validation.
- Dynamic firewall rule management.
- SQLite-based traffic logging with filtering and pagination.
- Firewall counter parsing and CORS support.

### 📊 Monitoring Dashboard

- Responsive enterprise SOC-inspired interface.
- React + TypeScript frontend with six dashboard sections.
- Automatic API Online/Offline status detection.
- Last successful backend health-check timestamp.
- Axios-based API communication layer.

## 🏗️ System Architecture

```text
                 ISOLATED NETWORK LAB
              (Linux Network Namespaces)

        WAN       LAN       DMZ       ADMIN
         │         │         │          │
         └─────────┴────┬────┴──────────┘
                        │
                ┌───────────────┐
                │   FIREWALL    │
                │   nftables    │
                │ Stateful ACL  │
                │ NAT / Filtering│
                └───────┬───────┘
                        │
              ┌─────────▼─────────┐
              │  Python Policy    │
              │     Engine        │
              └─────────┬─────────┘
                        │
              ┌─────────▼─────────┐
              │   FastAPI REST    │
              │      Backend      │
              └─────────┬─────────┘
                        │
               ┌────────▼────────┐
               │  SQLite Event   │
               │     Store       │
               └─────────────────┘

                        │ REST API
                        ▼
              ┌──────────────────┐
              │  React Dashboard │
              │   TypeScript     │
              │   Vite / Tailwind│
              └──────────────────┘
```

## 🧰 Technology Stack

| Layer                 | Technologies                          |
| --------------------- | ------------------------------------- |
| Backend               | Python 3.13, FastAPI, Pydantic        |
| Frontend              | React, TypeScript, Vite, Tailwind CSS |
| API & Databases       | Axios, REST, SQLite                   |
| Networking & Firewall | Linux namespaces, nftables            |
| Visualization         | Recharts                              |
| Testing               | pytest                                |
| Development           | Git, GitHub, VirtualBox, Kali Linux   |

## 🧪 Firewall Policy Model

The simulated firewall enforces a default-deny policy with explicitly defined access rules.

| Source                  | Destination   | Protocol | Port | Action |
| ----------------------- | ------------- | -------- | ---- | ------ |
| LAN                     | DMZ           | TCP      | 8080 | ALLOW  |
| LAN                     | Simulated WAN | TCP      | 8080 | ALLOW  |
| Other unmatched traffic | Any           | Any      | Any  | DENY   |

Additional rules support established/related traffic and NAT masquerading.

## 🔌 REST API

| Method   | Endpoint                           | Function                                  |
| -------- | ---------------------------------- | ----------------------------------------- |
| `GET`    | `/health`                          | Backend health check                      |
| `GET`    | `/api/v1/firewall/counters`        | Retrieve firewall counter snapshot        |
| `POST`   | `/api/v1/firewall/evaluate`        | Evaluate packet against firewall policies |
| `GET`    | `/api/v1/firewall/rules`           | Retrieve configured rules                 |
| `POST`   | `/api/v1/firewall/rules`           | Create a firewall rule                    |
| `DELETE` | `/api/v1/firewall/rules/{rule_id}` | Delete a firewall rule                    |
| `GET`    | `/api/v1/firewall/events`          | Retrieve persisted traffic events         |

Interactive API documentation is available through FastAPI Swagger UI at `/docs`.

## 🚀 Getting Started

### Prerequisites

- Python 3.13+
- Node.js and npm
- Git

### 1. Clone the repository

```bash
git clone https://github.com/aryanshu1911/enterprise-firewall-simulator.git
cd enterprise-firewall-simulator
```

### 2. Set up the backend

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the backend:

```bash
python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

### 3. Set up the frontend

Open a separate terminal:

```bash
cd dashboard
npm install
npm run dev
```

### 4. Access the application

| Service               | URL                                                          |
| --------------------- | ------------------------------------------------------------ |
| Dashboard             | [http://localhost:5173](http://localhost:5173)               |
| Backend API           | [http://localhost:8000](http://localhost:8000)               |
| Swagger Documentation | [http://localhost:8000/docs](http://localhost:8000/docs)     |

## ✅ Testing

The backend test suite currently contains **80 passing automated tests**.

Run the complete suite:

```bash
python -m pytest -v
```

Coverage includes:

- Firewall parsing and policy evaluation.
- API validation and rule management.
- SQLite event logging and filtering.
- CORS configuration.

## ⚠️ Current Implementation Limitations

- Firewall counters are currently parsed from a captured nftables sample file, not live firewall telemetry.
- Firewall rules are held in memory and reset when the backend restarts.
- Traffic events are persisted in SQLite.
- Backend health monitoring is integrated with the frontend; other dashboard sections are not yet fully connected to backend data.
- Security alert generation and automated anomaly detection are planned, not currently implemented.

## 🔒 Security & Isolation

This project uses an isolated Kali Linux environment running inside VirtualBox.

- Simulated network interfaces use Linux virtual Ethernet pairs and network namespaces.
- Firewall rules are restricted to the dedicated firewall namespace.
- The simulated WAN is not connected to the host's physical network.
- Windows Defender Firewall and the host's actual network configuration are not modified.

## 🗺️ Roadmap

| Status | Milestone |
|:---:|---|
| ✅ | Isolated enterprise network simulation |
| ✅ | nftables firewall configuration |
| ✅ | Python firewall policy engine |
| ✅ | FastAPI backend and REST endpoints |
| ✅ | SQLite traffic event persistence |
| ✅ | Initial React dashboard interface |
| ✅ | Backend health monitoring integration |
| ⬜ | Overview dashboard data integration |
| ⬜ | Traffic analytics and visualization |
| ⬜ | Live nftables telemetry integration |
| ⬜ | Security alert generation and anomaly detection |
| ⬜ | Persistent firewall rule storage |
| ⬜ | Authentication and role-based access control |
| ⬜ | Docker-based deployment |

---

<p align="center">
  <strong>Built to explore enterprise network security, firewall engineering and full-stack security monitoring.</strong>
  <br/>
  <sub>Developed as a hands-on cybersecurity engineering project.</sub>
</p>
