"""Common model for scheduled economic-calendar events."""

from dataclasses import dataclass
from datetime import datetime
from typing import Literal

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
