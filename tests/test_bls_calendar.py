from datetime import datetime, timezone
from io import BytesIO

import pytest

from nexa import bls_calendar


ICS_FEED = b"""BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//NEXA tests//EN
BEGIN:VEVENT
UID:bls-cpi-2027@example.test
DTSTAMP:20261225T120000Z
DTSTART;TZID=America/New_York:20270113T083000
SUMMARY:Consumer Price Index
END:VEVENT
BEGIN:VEVENT
UID:bls-other-2027@example.test
DTSTAMP:20261225T120000Z
DTSTART;TZID=America/New_York:20270114T100000
SUMMARY:Import and Export Price Indexes
END:VEVENT
END:VCALENDAR
"""


def test_fetch_bls_calendar_normalizes_events_and_preserves_provider_id(monkeypatch):
    def fake_urlopen(request, timeout):
        assert request.full_url == bls_calendar.BLS_ICS_URL
        assert timeout == 5
        return BytesIO(ICS_FEED)

    monkeypatch.setattr(bls_calendar, "urlopen", fake_urlopen)

    events = bls_calendar.fetch_bls_calendar(timeout=5)

    assert len(events) == 2
    assert events[0].event_name == "Consumer Price Index"
    assert events[0].impact == "high"
    assert events[0].provider_event_id == "bls-cpi-2027@example.test"
    assert events[0].scheduled_at == datetime(
        2027, 1, 13, 8, 30, tzinfo=timezone.utc
    ).astimezone(events[0].scheduled_at.tzinfo)
    assert events[0].source == "bls_ics"
    assert events[1].impact == "unknown"


def test_fetch_bls_calendar_rejects_invalid_ics(monkeypatch):
    monkeypatch.setattr(
        bls_calendar, "urlopen", lambda request, timeout: BytesIO(b"not an ICS feed")
    )

    with pytest.raises(ValueError, match="valid iCalendar"):
        bls_calendar.fetch_bls_calendar()


def test_fetch_bls_calendar_rejects_oversized_feed(monkeypatch):
    monkeypatch.setattr(
        bls_calendar,
        "urlopen",
        lambda request, timeout: BytesIO(b"x" * (bls_calendar._MAX_FEED_BYTES + 1)),
    )

    with pytest.raises(ValueError, match="5 MB"):
        bls_calendar.fetch_bls_calendar()


def test_fetch_bls_calendar_wraps_network_errors(monkeypatch):
    def fail(request, timeout):
        raise OSError("network unavailable")

    monkeypatch.setattr(bls_calendar, "urlopen", fail)

    with pytest.raises(RuntimeError, match="Could not download"):
        bls_calendar.fetch_bls_calendar()
