from datetime import datetime, timezone

import pytest

from nexa.calendar import ScheduledEvent
from nexa.calendar_sync import sync_calendar, sync_calendar_source


def event(name, scheduled_at, *, impact="high", source="demo", provider_event_id=None):
    return ScheduledEvent(
        event_name=name, country="United States", currency="USD",
        scheduled_at=datetime.fromisoformat(scheduled_at), impact=impact,
        source=source, provider_event_id=provider_event_id,
    )


def test_sync_detects_added_updated_and_removed_events():
    old = [event("US CPI", "2027-01-13T13:30:00+00:00"), event("Retail Sales", "2027-01-15T13:30:00+00:00")]
    incoming = [event("US CPI", "2027-01-14T13:30:00+00:00"), event("FOMC Minutes", "2027-01-20T19:00:00+00:00", impact="medium")]
    result = sync_calendar(old, incoming)
    assert [change.event_name for change in result.added] == ["FOMC Minutes"]
    assert [change.event_name for change in result.updated] == ["US CPI"]
    assert [change.event_name for change in result.removed] == ["Retail Sales"]
    assert result.updated[0].previous.scheduled_at == datetime(2027, 1, 13, 13, 30, tzinfo=timezone.utc)
    assert result.updated[0].current.scheduled_at == datetime(2027, 1, 14, 13, 30, tzinfo=timezone.utc)
    assert result.events == tuple(incoming)


def test_sync_reports_no_changes_for_identical_snapshots():
    snapshot = [event("US CPI", "2027-01-13T13:30:00+00:00")]
    result = sync_calendar(snapshot, snapshot)
    assert result.changes == ()
    assert result.events == tuple(snapshot)


def test_sync_rejects_duplicate_identity_in_snapshot():
    duplicate_events = [event("US CPI", "2027-01-13T13:30:00+00:00"), event("US CPI", "2027-01-14T13:30:00+00:00")]
    with pytest.raises(ValueError, match="Duplicate event identity"):
        sync_calendar([], duplicate_events)


def test_source_sync_preserves_other_providers_and_reports_bls_changes():
    current = [
        event("Old BLS release", "2027-01-10T13:30:00+00:00", source="bls_ics", provider_event_id="old"),
        event("Fed decision", "2027-01-11T19:00:00+00:00", source="fed"),
    ]
    incoming = [event("New BLS release", "2027-01-12T13:30:00+00:00", source="bls_ics", provider_event_id="new")]
    result = sync_calendar_source(current, incoming, source="bls_ics")
    assert [item.event_name for item in result.events] == ["Fed decision", "New BLS release"]
    assert [change.event_name for change in result.added] == ["New BLS release"]
    assert [change.event_name for change in result.removed] == ["Old BLS release"]


def test_source_sync_rejects_incoming_events_from_another_provider():
    incoming = [event("Fed decision", "2027-01-11T19:00:00+00:00", source="fed")]
    with pytest.raises(ValueError, match="selected source"):
        sync_calendar_source([], incoming, source="bls_ics")


def test_source_sync_can_remove_all_events_from_one_provider_only():
    current = [
        event("BLS release", "2027-01-10T13:30:00+00:00", source="bls_ics"),
        event("Fed decision", "2027-01-11T19:00:00+00:00", source="fed"),
    ]
    result = sync_calendar_source(current, [], source="bls_ics")
    assert [item.event_name for item in result.events] == ["Fed decision"]
    assert [change.event_name for change in result.removed] == ["BLS release"]
