# Network Topology and Configuration

## 1. Overview

The project uses Linux network namespaces in Kali Linux to simulate an enterprise network environment.

A dedicated firewall namespace connects four simulated network zones:

- WAN
- LAN
- DMZ
- Administration

Each network zone has its own isolated namespace and virtual Ethernet connection to the firewall namespace.

## 2. Network Addressing

| Network Zone | Namespace | Interface | IP Address |
|---|---|---|---|
| WAN | wan | wan-fw | 10.10.10.2/24 |
| WAN Gateway | fw | fw-wan | 10.10.10.1/24 |
| LAN | lan | lan-fw | 192.168.10.2/24 |
| LAN Gateway | fw | fw-lan | 192.168.10.1/24 |
| DMZ | dmz | dmz-fw | 192.168.20.2/24 |
| DMZ Gateway | fw | fw-dmz | 192.168.20.1/24 |
| Administration | admin | admin-fw | 192.168.30.2/24 |
| Administration Gateway | fw | fw-admin | 192.168.30.1/24 |

## 3. Virtual Network Connections

The firewall namespace acts as the central routing and filtering point.

The virtual Ethernet connections are:

- `wan-fw` ↔ `fw-wan`
- `lan-fw` ↔ `fw-lan`
- `dmz-fw` ↔ `fw-dmz`
- `admin-fw` ↔ `fw-admin`

All four gateway connections were tested successfully.

## 4. Routing Configuration

Each simulated network namespace uses its corresponding firewall interface as its default gateway.

| Namespace | Default Gateway |
|---|---|
| wan | 10.10.10.1 |
| lan | 192.168.10.1 |
| dmz | 192.168.20.1 |
| admin | 192.168.30.1 |

IPv4 forwarding is enabled inside the `fw` namespace to allow the firewall to route traffic between simulated network zones.

Root namespace IPv4 forwarding remains disabled.

## 5. Management Network

The Kali VM uses a VirtualBox host-only adapter for management connectivity.

| Component | Interface | IP Address |
|---|---|---|
| Windows host | Ethernet 3 | 192.168.98.1/24 |
| Kali VM | eth0 | 192.168.98.10/24 |

This management network is separate from the simulated enterprise network.

The project firewall rules are not applied to the Kali root namespace.

## 6. Network Isolation

The following isolation measures are used:

- Project firewall rules are restricted to the `fw` namespace.
- Root namespace forwarding remains disabled.
- No bridged network adapter is used for the simulated enterprise network.
- The simulated WAN is a private network namespace, not the user's actual internet connection.
- Windows Defender Firewall is not modified by the project.

Linux network namespaces share the Kali Linux kernel. They provide network isolation within the VM but are not equivalent to separate physical machines or independent kernels.

## 7. Verification

The following checks have been performed:

- All simulated network interfaces were brought UP.
- Gateway connectivity was verified across all four zones.
- Default routes were checked.
- IPv4 forwarding was verified as enabled inside `fw`.
- Root namespace IPv4 forwarding was verified as disabled.

## 8. Current Status

The network topology and basic connectivity are implemented and verified in the Kali Linux lab.