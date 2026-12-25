import json
from datetime import datetime, timezone

import pytest

from nexa.calendar_io import load_calendar


def write_calendar(tmp_path, payload):
    path = tmp_path / "calendar.json"
    path.write_text(json.dumps(payload), encoding="utf-8")
    return path


def test_load_calendar_reads_events_and_timezone(tmp_path):
    path = write_calendar(
        tmp_path,
        {
            "timezone": "UTC",
            "events": [
                {
                    "event_name": "US CPI (demo)",
                    "country": "United States",
                    "currency": "USD",
                    "scheduled_at": "2026-12-30T13:30:00+00:00",
                    "impact": "high",
                    "source": "manual_sample",
                }
            ],
        },
    )

    events = load_calendar(path)

    assert len(events) == 1
    assert events[0].event_name == "US CPI (demo)"
    assert events[0].scheduled_at == datetime(
        2026, 12, 30, 13, 30, tzinfo=timezone.utc
    )
    assert events[0].impact == "high"


def test_load_calendar_uses_safe_optional_defaults(tmp_path):
    path = write_calendar(
        tmp_path,
        {
            "events": [
                {
                    "event_name": "Demo event",
                    "country": "United States",
                    "currency": "USD",
                    "scheduled_at": "2026-12-30T13:30:00+00:00",
                }
            ]
        },
    )

    event = load_calendar(path)[0]
    assert event.impact == "unknown"
    assert event.source == "unknown"


def test_load_calendar_rejects_missing_events_array(tmp_path):
    path = write_calendar(tmp_path, {"timezone": "UTC"})
    with pytest.raises(ValueError, match="events"):
        load_calendar(path)


def test_load_calendar_rejects_missing_required_field(tmp_path):
    path = write_calendar(
        tmp_path,
        {
            "events": [
                {
                    "event_name": "Demo event",
                    "country": "United States",
                    "currency": "USD",
                }
            ]
        },
    )
    with pytest.raises(ValueError, match="scheduled_at"):
        load_calendar(path)


def test_load_calendar_rejects_datetime_without_timezone(tmp_path):
    path = write_calendar(
        tmp_path,
        {
            "events": [
                {
                    "event_name": "Demo event",
                    "country": "United States",
                    "currency": "USD",
                    "scheduled_at": "2026-12-30T13:30:00",
                }
            ]
        },
    )
    with pytest.raises(ValueError, match="timezone"):
        load_calendar(path)


def test_load_calendar_rejects_invalid_json(tmp_path):
    path = tmp_path / "broken.json"
    path.write_text("{not valid json", encoding="utf-8")
    with pytest.raises(ValueError, match="Invalid JSON"):
        load_calendar(path)
