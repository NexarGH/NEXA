from datetime import datetime, timezone

import pytest

from nexa.calendar import ScheduledEvent, upcoming_events, published_events


def event(name, day, hour=12):
    return ScheduledEvent(
        event_name=name,
        country="United States",
        currency="USD",
        scheduled_at=datetime(2026, 12, day, hour, tzinfo=timezone.utc),
        impact="high",
    )


def test_scheduled_event_accepts_timezone_aware_datetime():
    item = event("US CPI", 30, 13)
    assert item.currency == "USD"
    assert item.impact == "high"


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
    [("event_name", ""), ("country", ""), ("currency", ""), ("source", "")],
)
def test_scheduled_event_rejects_empty_required_text(field, value):
    values = {
        "event_name": "US CPI",
        "country": "United States",
        "currency": "USD",
        "scheduled_at": datetime(2026, 12, 30, 13, tzinfo=timezone.utc),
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
            scheduled_at=datetime(2026, 12, 30, 13, tzinfo=timezone.utc),
            impact="urgent",
        )


def test_upcoming_events_are_filtered_and_sorted():
    now = datetime(2026, 12, 25, 12, tzinfo=timezone.utc)
    events = [event("Later", 31), event("Already happened", 24), event("Sooner", 26)]
    result = upcoming_events(events, now=now)
    assert [item.event_name for item in result] == ["Sooner", "Later"]


def test_published_events_are_filtered_and_sorted():
    now = datetime(2026, 12, 25, 12, tzinfo=timezone.utc)
    events = [event("Later", 31), event("Older", 23), event("Yesterday", 24)]
    result = published_events(events, now=now)
    assert [item.event_name for item in result] == ["Older", "Yesterday"]


def test_event_at_exact_now_is_still_upcoming():
    now = datetime(2026, 12, 25, 12, tzinfo=timezone.utc)
    assert len(upcoming_events([event("Now", 25)], now=now)) == 1


def test_helpers_reject_naive_now():
    with pytest.raises(ValueError, match="timezone"):
        upcoming_events([], now=datetime(2026, 12, 25, 12))
