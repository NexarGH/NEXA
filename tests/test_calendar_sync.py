from datetime import datetime, timezone

import pytest

from nexa.calendar import ScheduledEvent
from nexa.calendar_sync import sync_calendar


def event(name, scheduled_at, *, impact="high", source="demo"):
    return ScheduledEvent(
        event_name=name,
        country="United States",
        currency="USD",
        scheduled_at=datetime.fromisoformat(scheduled_at),
        impact=impact,
        source=source,
    )


def test_sync_detects_added_updated_and_removed_events():
    old = [
        event("US CPI", "2027-01-13T13:30:00+00:00"),
        event("Retail Sales", "2027-01-15T13:30:00+00:00"),
    ]
    incoming = [
        event("US CPI", "2027-01-14T13:30:00+00:00"),
        event("FOMC Minutes", "2027-01-20T19:00:00+00:00", impact="medium"),
    ]

    result = sync_calendar(old, incoming)

    assert [change.event_name for change in result.added] == ["FOMC Minutes"]
    assert [change.event_name for change in result.updated] == ["US CPI"]
    assert [change.event_name for change in result.removed] == ["Retail Sales"]
    assert result.updated[0].previous.scheduled_at == datetime(
        2027, 1, 13, 13, 30, tzinfo=timezone.utc
    )
    assert result.updated[0].current.scheduled_at == datetime(
        2027, 1, 14, 13, 30, tzinfo=timezone.utc
    )
    assert result.events == tuple(incoming)


def test_sync_reports_no_changes_for_identical_snapshots():
    snapshot = [event("US CPI", "2027-01-13T13:30:00+00:00")]

    result = sync_calendar(snapshot, snapshot)

    assert result.changes == ()
    assert result.events == tuple(snapshot)


def test_sync_rejects_duplicate_identity_in_snapshot():
    duplicate_events = [
        event("US CPI", "2027-01-13T13:30:00+00:00"),
        event("US CPI", "2027-01-14T13:30:00+00:00"),
    ]

    with pytest.raises(ValueError, match="Duplicate event identity"):
        sync_calendar([], duplicate_events)
