"""SQLite persistence for NEXA's economic calendar."""

import sqlite3
from pathlib import Path
from typing import Iterable

from .calendar import ScheduledEvent

_SCHEMA = """
CREATE TABLE IF NOT EXISTS scheduled_events (
    id INTEGER PRIMARY KEY,
    event_name TEXT NOT NULL,
    country TEXT NOT NULL,
    currency TEXT NOT NULL,
    scheduled_at TEXT NOT NULL,
    impact TEXT NOT NULL,
    source TEXT NOT NULL,
    provider_event_id TEXT
);
CREATE INDEX IF NOT EXISTS idx_scheduled_events_time
    ON scheduled_events (scheduled_at);
"""


def initialize_database(database_path: str | Path) -> None:
    """Create the database file and calendar table when they do not exist."""
    path = Path(database_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path) as connection:
        connection.executescript(_SCHEMA)


def save_calendar(
    database_path: str | Path, events: Iterable[ScheduledEvent]
) -> None:
    """Atomically replace the stored calendar with the supplied full snapshot."""
    path = Path(database_path)
    initialize_database(path)
    rows = [
        (
            event.event_name,
            event.country,
            event.currency,
            event.scheduled_at.isoformat(),
            event.impact,
            event.source,
            event.provider_event_id,
        )
        for event in events
    ]

    with sqlite3.connect(path) as connection:
        connection.execute("DELETE FROM scheduled_events")
        connection.executemany(
            """
            INSERT INTO scheduled_events (
                event_name, country, currency, scheduled_at,
                impact, source, provider_event_id
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            rows,
        )


def load_stored_calendar(database_path: str | Path) -> list[ScheduledEvent]:
    """Read the stored calendar in chronological order."""
    path = Path(database_path)
    if not path.exists():
        return []

    with sqlite3.connect(path) as connection:
        rows = connection.execute(
            """
            SELECT event_name, country, currency, scheduled_at,
                   impact, source, provider_event_id
            FROM scheduled_events
            ORDER BY scheduled_at, id
            """
        ).fetchall()

    from datetime import datetime

    return [
        ScheduledEvent(
            event_name=row[0],
            country=row[1],
            currency=row[2],
            scheduled_at=datetime.fromisoformat(row[3]),
            impact=row[4],
            source=row[5],
            provider_event_id=row[6],
        )
        for row in rows
    ]
