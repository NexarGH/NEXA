from datetime import datetime, timezone

import pytest

from nexa.calendar import ScheduledEvent


def test_scheduled_event_accepts_timezone_aware_datetime():
    event = ScheduledEvent(
        event_name="US CPI",
        country="United States",
        currency="USD",
        scheduled_at=datetime(2026, 12, 30, 13, 30, tzinfo=timezone.utc),
        impact="high",
    )
    assert event.currency == "USD"
    assert event.impact == "high"


def test_scheduled_event_rejects_naive_datetime():
    with pytest.raises(ValueError, match="timezone"):
        ScheduledEvent(
            event_name="US CPI",
            country="United States",
            currency="USD",
            scheduled_at=datetime(2026, 12, 30, 13, 30),
        )


@pytest.mark.parametrize(
    "field,value",
    [
        ("event_name", ""),
        ("country", ""),
        ("currency", ""),
        ("source", ""),
    ],
)
def test_scheduled_event_rejects_empty_required_text(field, value):
    values = {
        "event_name": "US CPI",
        "country": "United States",
        "currency": "USD",
        "scheduled_at": datetime(2026, 12, 30, 13, 30, tzinfo=timezone.utc),
        "source": "manual_sample",
    }
    values[field] = value
    with pytest.raises(ValueError):
        ScheduledEvent(**values)


def test_scheduled_event_rejects_unknown_impact():
    with pytest.raises(ValueError, match="impact"):
        ScheduledEvent(
            event_name="US CPI",
            country="United States",
            currency="USD",
            scheduled_at=datetime(2026, 12, 30, 13, 30, tzinfo=timezone.utc),
            impact="urgent",
        )
