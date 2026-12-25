"""Common model and simple helpers for scheduled economic events."""

from dataclasses import dataclass
from datetime import datetime
from typing import Iterable, Literal

Impact = Literal["low", "medium", "high", "unknown"]


@dataclass(frozen=True)
class ScheduledEvent:
    """A scheduled economic event, independent of its data provider."""

    event_name: str
    country: str
    currency: str
    scheduled_at: datetime
    impact: Impact = "unknown"
    source: str = "manual_sample"

    def __post_init__(self) -> None:
        if not self.event_name.strip():
            raise ValueError("event_name cannot be empty")
        if not self.country.strip():
            raise ValueError("country cannot be empty")
        if not self.currency.strip():
            raise ValueError("currency cannot be empty")
        if self.scheduled_at.tzinfo is None or self.scheduled_at.utcoffset() is None:
            raise ValueError("scheduled_at must include a timezone")
        if self.impact not in {"low", "medium", "high", "unknown"}:
            raise ValueError("impact must be low, medium, high, or unknown")
        if not self.source.strip():
            raise ValueError("source cannot be empty")


def upcoming_events(
    events: Iterable[ScheduledEvent], *, now: datetime
) -> list[ScheduledEvent]:
    """Return events scheduled at or after now, ordered from soonest to latest."""
    _validate_now(now)
    return sorted(
        (event for event in events if event.scheduled_at >= now),
        key=lambda event: event.scheduled_at,
    )


def published_events(
    events: Iterable[ScheduledEvent], *, now: datetime
) -> list[ScheduledEvent]:
    """Return events whose scheduled time has passed, oldest first."""
    _validate_now(now)
    return sorted(
        (event for event in events if event.scheduled_at < now),
        key=lambda event: event.scheduled_at,
    )


def _validate_now(now: datetime) -> None:
    if now.tzinfo is None or now.utcoffset() is None:
        raise ValueError("now must include a timezone")
