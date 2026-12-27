
import sqlite3
from datetime import datetime, timezone
from ipaddress import ip_address
from pathlib import Path
from typing import Optional


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DB_PATH = PROJECT_ROOT / "data" / "firewall_events.db"


class SQLiteEventStore:
    """Persistent storage for simulated firewall traffic events."""

    def __init__(self, db_path: Optional[str | Path] = None):
        self.db_path = Path(db_path) if db_path else DEFAULT_DB_PATH
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.initialize()

    def _connect(self):
        connection = sqlite3.connect(self.db_path, timeout=10)
        connection.row_factory = sqlite3.Row
        return connection

    def initialize(self):
        """Create the event table and indexes if they do not exist."""

        with self._connect() as connection:
            connection.execute("PRAGMA journal_mode = WAL")

            connection.execute("""
                CREATE TABLE IF NOT EXISTS traffic_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    source_ip TEXT NOT NULL,
                    destination_ip TEXT NOT NULL,
                    protocol TEXT NOT NULL
                        CHECK(protocol IN ('tcp', 'udp', 'icmp')),
                    destination_port INTEGER
                        CHECK(destination_port IS NULL OR
                              destination_port BETWEEN 1 AND 65535),
                    decision TEXT NOT NULL
                        CHECK(decision IN ('ALLOW', 'DENY')),
                    rule_id TEXT,
                    rule_name TEXT NOT NULL,
                    reason TEXT NOT NULL,
                    timestamp TEXT NOT NULL
                )
            """)

            connection.execute("""
                CREATE INDEX IF NOT EXISTS idx_events_timestamp
                ON traffic_events(timestamp)
            """)

            connection.execute("""
                CREATE INDEX IF NOT EXISTS idx_events_decision
                ON traffic_events(decision)
            """)

    @staticmethod
    def _validate_event(
        source_ip,
        destination_ip,
        protocol,
        destination_port,
        decision,
        rule_name,
        reason,
    ):
        ip_address(source_ip)
        ip_address(destination_ip)

        if protocol not in ("tcp", "udp", "icmp"):
            raise ValueError("Unsupported protocol.")

        if decision not in ("ALLOW", "DENY"):
            raise ValueError("Decision must be ALLOW or DENY.")

        if not rule_name or not reason:
            raise ValueError("Rule name and reason cannot be empty.")

        if destination_port is not None:
            if (
                not isinstance(destination_port, int)
                or isinstance(destination_port, bool)
                or not 1 <= destination_port <= 65535
            ):
                raise ValueError("Invalid destination port.")

        if protocol == "icmp" and destination_port is not None:
            raise ValueError("ICMP events cannot have a destination port.")

    def record_event(
        self,
        source_ip: str,
        destination_ip: str,
        protocol: str,
        decision: str,
        rule_name: str,
        reason: str,
        destination_port: Optional[int] = None,
        rule_id: Optional[str] = None,
    ) -> dict:
        """Validate and persist a firewall evaluation event."""

        self._validate_event(
            source_ip,
            destination_ip,
            protocol,
            destination_port,
            decision,
            rule_name,
            reason,
        )

        timestamp = datetime.now(timezone.utc).isoformat()

        with self._connect() as connection:
            cursor = connection.execute(
                """
                INSERT INTO traffic_events (
                    source_ip,
                    destination_ip,
                    protocol,
                    destination_port,
                    decision,
                    rule_id,
                    rule_name,
                    reason,
                    timestamp
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    str(ip_address(source_ip)),
                    str(ip_address(destination_ip)),
                    protocol,
                    destination_port,
                    decision,
                    rule_id,
                    rule_name,
                    reason,
                    timestamp,
                ),
            )

            event_id = cursor.lastrowid

            row = connection.execute(
                "SELECT * FROM traffic_events WHERE id = ?",
                (event_id,),
            ).fetchone()

            return dict(row)

    def get_events(
        self,
        decision: Optional[str] = None,
        source_ip: Optional[str] = None,
        limit: int = 50,
        offset: int = 0,
    ) -> list[dict]:
        """Retrieve traffic events with optional filters and pagination."""

        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 500:
            raise ValueError("Limit must be between 1 and 500.")

        if not isinstance(offset, int) or isinstance(offset, bool) or offset < 0:
            raise ValueError("Offset must be a non-negative integer.")

        if decision is not None and decision not in ("ALLOW", "DENY"):
            raise ValueError("Decision must be ALLOW or DENY.")

        if source_ip is not None:
            source_ip = str(ip_address(source_ip))

        conditions = []
        parameters = []

        if decision:
            conditions.append("decision = ?")
            parameters.append(decision)

        if source_ip:
            conditions.append("source_ip = ?")
            parameters.append(source_ip)

        query = "SELECT * FROM traffic_events"

        if conditions:
            query += " WHERE " + " AND ".join(conditions)

        query += " ORDER BY id DESC LIMIT ? OFFSET ?"
        parameters.extend([limit, offset])

        with self._connect() as connection:
            rows = connection.execute(query, parameters).fetchall()
            return [dict(row) for row in rows]
