# Testing and Validation Record

## 1. Purpose

This document records the tests performed during the initial implementation of the Enterprise Firewall & Network Infrastructure Security Simulator.

Testing covers network connectivity, firewall enforcement and Python firewall-counter parsing.

## 2. Testing Environment

| Component | Configuration |
|---|---|
| Host OS | Windows 11 |
| Virtualization | Oracle VirtualBox |
| Firewall environment | Kali Linux |
| Firewall technology | nftables |
| Programming language | Python 3.13.15 |
| Test framework | pytest 9.2.0 |
| Project environment | Python virtual environment |

## 3. Network Connectivity Tests

The following checks were performed:

| Test | Expected Result | Observed Result |
|---|---|---|
| WAN to firewall gateway | Reachable | Passed |
| LAN to firewall gateway | Reachable | Passed |
| DMZ to firewall gateway | Reachable | Passed |
| Admin to firewall gateway | Reachable | Passed |
| Default routes | Correct gateway configured | Verified |
| Firewall namespace IPv4 forwarding | Enabled | Verified |
| Root namespace IPv4 forwarding | Disabled | Verified |

## 4. Firewall Enforcement Tests

### Test Case 1: Authorized LAN-to-DMZ Communication

**Objective:** Verify that authorized LAN traffic can access the DMZ HTTP service.

**Test configuration:**
- Source namespace: `lan`
- Destination namespace: `dmz`
- Destination IP: `192.168.20.2`
- TCP port: `8080`

**Expected result:** HTTP request should succeed.

**Observed result:** HTTP `200 OK`.

**Status:** PASS

### Test Case 2: Unauthorized WAN-to-DMZ Communication

**Objective:** Verify that WAN traffic cannot access the DMZ HTTP service under the current policy.

**Test configuration:**
- Source namespace: `wan`
- Destination namespace: `dmz`
- Destination IP: `192.168.20.2`
- TCP port: `8080`

**Expected result:** Traffic should be dropped.

**Observed result:** Connection attempt timed out and the firewall drop counter increased.

**Status:** PASS

## 5. Python Unit Tests

The firewall-counter parser was tested using pytest.

The following eight unit tests passed:

1. `test_parse_all_counters`
2. `test_zero_counters_are_valid`
3. `test_missing_rule_raises_error`
4. `test_empty_output_raises_error`
5. `test_invalid_input_raises_error`
6. `test_multiline_output_is_supported`
7. `test_snapshot_contains_timestamp`
8. `test_unrelated_counter_does_not_replace_expected_rule`

**Result:** 8 passed.

## 6. Integration Test

An additional integration test was created using actual nftables output captured from the Kali firewall namespace.

Test:

`test_parse_actual_kali_firewall_output`

The test verifies extraction of:

- Established/related packet and byte counters.
- LAN-to-DMZ packet and byte counters.
- Dropped packet and byte counters.

Expected values:

| Counter | Packets | Bytes |
|---|---:|---:|
| Established/related | 9 | 714 |
| LAN-to-DMZ | 1 | 60 |
| Dropped | 8 | 480 |

**Result:** 1 passed.

## 7. Overall Test Results

| Test Category | Passed | Failed |
|---|---:|---:|
| Python unit tests | 8 | 0 |
| Parser integration tests | 1 | 0 |
| Total automated tests | 9 | 0 |

Network connectivity and firewall enforcement tests also produced their expected results.

## 8. Known Limitations

- Firewall logging messages have not yet been confirmed in the Kali system logs.
- The Python parser has been tested against the current captured nftables output, but broader rule-format variations have not been validated.
- Database persistence and API integration are not implemented.
- Dashboard and advanced security-detection functionality remain pending.

## 9. Conclusion

The initial network simulation and firewall enforcement foundation has been implemented and validated.

The isolated Kali environment successfully demonstrates basic network segmentation, authorized LAN-to-DMZ communication, blocked WAN-to-DMZ communication and Python-based firewall counter parsing.

The next development phase will focus on backend integration and structured storage of monitoring data.