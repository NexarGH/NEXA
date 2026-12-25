"""Free official BLS economic release calendar adapter (iCalendar/ICS)."""

from urllib.error import URLError
from urllib.request import Request, urlopen

from icalendar import Calendar

from .calendar import ScheduledEvent

BLS_ICS_URL = "https://www.bls.gov/schedule/news_release/bls.ics"
_SOURCE = "bls_ics"
_MAX_FEED_BYTES = 5_000_000
_HIGH_IMPACT_TERMS = (
    "consumer price index",
    "employment situation",
    "producer price index",
)


def fetch_bls_calendar(*, timeout: float = 15.0) -> list[ScheduledEvent]:
    """Download and normalize upcoming BLS releases from its public ICS feed.

    No API key is required. Events without a timezone-aware date/time are
    rejected rather than assigned an assumed timezone.
    """
    request = Request(
        BLS_ICS_URL,
        headers={"User-Agent": "NEXA-calendar/0.1 (open-source research project)"},
    )
    try:
        with urlopen(request, timeout=timeout) as response:
            payload = response.read(_MAX_FEED_BYTES + 1)
    except (OSError, URLError) as exc:
        raise RuntimeError(f"Could not download the official BLS calendar: {exc}") from exc

    if len(payload) > _MAX_FEED_BYTES:
        raise ValueError("BLS calendar feed exceeds the 5 MB safety limit")

    try:
        calendar = Calendar.from_ical(payload)
    except Exception as exc:
        raise ValueError("The BLS calendar response is not valid iCalendar data") from exc

    events: list[ScheduledEvent] = []
    for component in calendar.walk("VEVENT"):
        summary = str(component.get("summary", "")).strip()
        uid = str(component.get("uid", "")).strip()
        start = component.get("dtstart")
        if not summary or not uid or start is None:
            continue

        scheduled_at = start.dt
        if not hasattr(scheduled_at, "tzinfo"):
            # A date-only value has no release time and cannot safely be used
            # as a scheduled timestamp by the current NEXA event model.
            continue
        if scheduled_at.tzinfo is None or scheduled_at.utcoffset() is None:
            raise ValueError(
                f"BLS event {summary!r} has no timezone-aware release time"
            )

        normalized_name = " ".join(summary.split())
        lowered_name = normalized_name.casefold()
        impact = (
            "high"
            if any(term in lowered_name for term in _HIGH_IMPACT_TERMS)
            else "unknown"
        )
        events.append(
            ScheduledEvent(
                event_name=normalized_name,
                country="United States",
                currency="USD",
                scheduled_at=scheduled_at,
                impact=impact,
                source=_SOURCE,
                provider_event_id=uid,
            )
        )

    return sorted(events, key=lambda event: event.scheduled_at)
