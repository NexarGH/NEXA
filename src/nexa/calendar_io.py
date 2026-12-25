"""Read provider-neutral scheduled events from a JSON calendar file."""

import json
from datetime import datetime
from pathlib import Path

from .calendar import ScheduledEvent

_REQUIRED_FIELDS = {
    "event_name",
    "country",
    "currency",
    "scheduled_at",
}


def load_calendar(path: str | Path) -> list[ScheduledEvent]:
    """Load and validate events from a JSON file.

    The file must contain an object with an "events" array. Each event must
    include event_name, country, currency, and an ISO-8601 scheduled_at value
    with a timezone offset.
    """
    calendar_path = Path(path)
    try:
        with calendar_path.open("r", encoding="utf-8") as file:
            payload = json.load(file)
    except json.JSONDecodeError as exc:
        raise ValueError(
            f"Invalid JSON in {calendar_path}: {exc.msg} at line {exc.lineno}"
        ) from exc

    if not isinstance(payload, dict):
        raise ValueError("Calendar JSON must contain a top-level object")

    raw_events = payload.get("events")
    if not isinstance(raw_events, list):
        raise ValueError("Calendar JSON must contain an 'events' array")

    events: list[ScheduledEvent] = []
    for index, item in enumerate(raw_events):
        if not isinstance(item, dict):
            raise ValueError(f"Event at index {index} must be an object")

        missing = sorted(_REQUIRED_FIELDS - item.keys())
        if missing:
            raise ValueError(
                f"Event at index {index} is missing fields: {', '.join(missing)}"
            )

        try:
            scheduled_at = datetime.fromisoformat(item["scheduled_at"])
        except (TypeError, ValueError) as exc:
            raise ValueError(
                f"Event at index {index} has an invalid scheduled_at value"
            ) from exc

        try:
            events.append(
                ScheduledEvent(
                    event_name=item["event_name"],
                    country=item["country"],
                    currency=item["currency"],
                    scheduled_at=scheduled_at,
                    impact=item.get("impact", "unknown"),
                    source=item.get("source", "unknown"),
                    provider_event_id=item.get("provider_event_id"),
                )
            )
        except (AttributeError, TypeError, ValueError) as exc:
            raise ValueError(f"Invalid event at index {index}: {exc}") from exc

    return events
