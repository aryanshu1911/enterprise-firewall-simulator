
import pytest

from database.event_store import SQLiteEventStore


@pytest.fixture
def store(tmp_path):
    return SQLiteEventStore(tmp_path / "test_events.db")


def create_event(store, **overrides):
    event = {
        "source_ip": "192.168.10.2",
        "destination_ip": "192.168.20.2",
        "protocol": "tcp",
        "destination_port": 8080,
        "decision": "ALLOW",
        "rule_id": "FW-001",
        "rule_name": "LAN-to-DMZ",
        "reason": "Matched firewall rule: LAN-to-DMZ",
    }
    event.update(overrides)
    return store.record_event(**event)


def test_database_initialization(store):
    events = store.get_events()
    assert events == []


def test_record_allow_event(store):
    event = create_event(store)

    assert event["id"] == 1
    assert event["decision"] == "ALLOW"
    assert event["rule_id"] == "FW-001"


def test_record_deny_event(store):
    event = create_event(
        store,
        decision="DENY",
        rule_id=None,
        rule_name="DEFAULT_DENY",
    )

    assert event["decision"] == "DENY"
    assert event["rule_id"] is None


def test_timestamp_is_generated_in_utc(store):
    event = create_event(store)

    assert event["timestamp"].endswith("+00:00")


def test_get_events_returns_newest_first(store):
    create_event(store, rule_id="FW-001")
    create_event(store, rule_id="FW-002")

    events = store.get_events()

    assert len(events) == 2
    assert events[0]["rule_id"] == "FW-002"


def test_filter_events_by_decision(store):
    create_event(store, decision="ALLOW")
    create_event(store, decision="DENY", rule_id=None)

    events = store.get_events(decision="DENY")

    assert len(events) == 1
    assert events[0]["decision"] == "DENY"


def test_filter_events_by_source_ip(store):
    create_event(store, source_ip="192.168.10.2")
    create_event(store, source_ip="192.168.30.2")

    events = store.get_events(source_ip="192.168.30.2")

    assert len(events) == 1
    assert events[0]["source_ip"] == "192.168.30.2"


def test_event_pagination(store):
    for index in range(5):
        create_event(store, rule_id=f"FW-{index:03d}")

    events = store.get_events(limit=2, offset=1)

    assert len(events) == 2
    assert events[0]["rule_id"] == "FW-003"
    assert events[1]["rule_id"] == "FW-002"


def test_invalid_source_ip_rejected(store):
    with pytest.raises(ValueError):
        create_event(store, source_ip="not-an-ip")


def test_invalid_destination_ip_rejected(store):
    with pytest.raises(ValueError):
        create_event(store, destination_ip="not-an-ip")


def test_invalid_protocol_rejected(store):
    with pytest.raises(ValueError):
        create_event(store, protocol="ftp")


def test_invalid_decision_rejected(store):
    with pytest.raises(ValueError):
        create_event(store, decision="BLOCK")


def test_invalid_destination_port_rejected(store):
    with pytest.raises(ValueError):
        create_event(store, destination_port=70000)


def test_icmp_event_cannot_have_port(store):
    with pytest.raises(ValueError):
        create_event(store, protocol="icmp")


def test_invalid_pagination_rejected(store):
    with pytest.raises(ValueError):
        store.get_events(limit=0)

    with pytest.raises(ValueError):
        store.get_events(offset=-1)


def test_invalid_decision_filter_rejected(store):
    with pytest.raises(ValueError):
        store.get_events(decision="BLOCK")


def test_event_persists_after_reinitialization(tmp_path):
    db_path = tmp_path / "persistent_events.db"

    first_store = SQLiteEventStore(db_path)
    create_event(first_store)

    second_store = SQLiteEventStore(db_path)
    events = second_store.get_events()

    assert len(events) == 1
    assert events[0]["rule_id"] == "FW-001"
