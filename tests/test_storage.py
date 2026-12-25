from datetime import datetime, timezone

from nexa.calendar import ScheduledEvent
from nexa.storage import initialize_database, load_stored_calendar, save_calendar


def sample_events():
    return [
        ScheduledEvent(
            event_name="US CPI",
            country="United States",
            currency="USD",
            scheduled_at=datetime(2027, 1, 13, 13, 30, tzinfo=timezone.utc),
            impact="high",
            source="bls_ics",
            provider_event_id="cpi-2027-01",
        ),
        ScheduledEvent(
            event_name="FOMC Minutes",
            country="United States",
            currency="USD",
            scheduled_at=datetime(2027, 1, 14, 19, 0, tzinfo=timezone.utc),
            source="fed_demo",
        ),
    ]


def test_initialize_database_creates_parent_and_database(tmp_path):
    database = tmp_path / "data" / "nexa_data.db"

    initialize_database(database)

    assert database.exists()


def test_load_missing_database_returns_empty_list(tmp_path):
    assert load_stored_calendar(tmp_path / "missing.db") == []


def test_save_and_reload_calendar_preserves_event_data(tmp_path):
    database = tmp_path / "nexa_data.db"
    events = sample_events()

    save_calendar(database, events)
    loaded = load_stored_calendar(database)

    assert loaded == events


def test_save_replaces_previous_snapshot(tmp_path):
    database = tmp_path / "nexa_data.db"
    first_snapshot = sample_events()
    second_snapshot = [first_snapshot[0]]

    save_calendar(database, first_snapshot)
    save_calendar(database, second_snapshot)

    assert load_stored_calendar(database) == second_snapshot


def test_save_empty_snapshot_clears_calendar(tmp_path):
    database = tmp_path / "nexa_data.db"
    save_calendar(database, sample_events())

    save_calendar(database, [])

    assert load_stored_calendar(database) == []
