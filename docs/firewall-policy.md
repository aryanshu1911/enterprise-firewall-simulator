# Firewall Policy and Rule Configuration

## 1. Overview

The project uses nftables inside the dedicated Kali Linux `fw` network namespace to enforce traffic-filtering policies between simulated enterprise network zones.

The forwarding chain uses a default-deny policy. Traffic is permitted only when it matches an explicitly configured rule or an established connection state.

## 2. Firewall Table and Chains

Firewall table:

`inet enterprise_fw`

Configured chains:

| Chain | Hook | Policy |
|---|---|---|
| input | input | accept |
| forward | forward | drop |
| output | output | accept |

The `forward` chain controls traffic passing between network namespaces.

The input and output chains currently retain their accept policies.

## 3. Configured Forwarding Rules

### Rule 1: Established and Related Connections

```nft
ct state established,related counter accept
```

Purpose:

Allows packets belonging to established or related connections. This permits return traffic for previously authorized communication.

### Rule 2: LAN-to-DMZ HTTP Access

```nft
iifname "fw-lan" oifname "fw-dmz" ip saddr 192.168.10.0/24 ip daddr 192.168.20.2 tcp dport 8080 counter accept
```

Purpose:

Allows TCP traffic originating from the LAN network and destined for the DMZ server at `192.168.20.2` on port `8080`.

### Rule 3: Default-Deny Drop

```nft
counter log prefix "FW-DROP: " flags all drop
```

Purpose:

Drops forwarded packets that do not match the preceding allow rules and maintains packet and byte counters.

The logging rule is configured, but successful visibility of its messages in the Kali system logs has not yet been verified.

## 4. Traffic Policy Summary

| Source | Destination | Protocol / Port | Expected Result |
|---|---|---|---|
| LAN | DMZ server | TCP 8080 | Allow |
| WAN | DMZ server | TCP 8080 | Drop |
| Other forwarded traffic | Any | Any | Drop unless established/related |

## 5. Validation Results

### Test 1: Authorized LAN-to-DMZ Traffic

A Python HTTP server was started inside the DMZ namespace, bound to:

`192.168.20.2:8080`

A request was sent from the LAN namespace.

Observed result:

- HTTP response: `200 OK`
- Traffic was permitted by the explicit LAN-to-DMZ rule.

### Test 2: Unauthorized WAN-to-DMZ Traffic

A request was sent from the WAN namespace to the same DMZ server.

Observed result:

- The request timed out.
- The firewall drop counter increased.
- The default-deny rule matched the unauthorized forwarded traffic.

## 6. Observed Firewall Counters

At the time of the captured nftables output:

| Rule | Packets | Bytes |
|---|---:|---:|
| Established/related | 9 | 714 |
| LAN-to-DMZ | 1 | 60 |
| Dropped | 8 | 480 |

These are observed counter values from one test snapshot, not permanent or expected values.

## 7. Security Considerations

- Firewall rules are applied only inside the dedicated `fw` namespace.
- Forwarded traffic is denied by default.
- Only explicitly authorized traffic is permitted.
- Connection tracking is used to support established and related connections.
- Packet and byte counters provide basic monitoring information.
- The current configuration is a laboratory implementation and should not be treated as a production firewall policy.

## 8. Current Limitations

- Only one explicit application-access rule has been configured.
- Additional segmentation policies are pending.
- Logging visibility requires further investigation.
- NAT, VPN and advanced threat-detection capabilities are not yet implemented.

## 9. Implementation Status

Basic stateful packet filtering, explicit LAN-to-DMZ access and default-deny forwarding have been implemented and tested in the isolated Kali Linux environment.