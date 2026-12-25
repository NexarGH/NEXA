"""Compare calendar snapshots and report added, updated, and removed events."""

from dataclasses import dataclass
from typing import Literal, Sequence

from .calendar import ScheduledEvent

ChangeType = Literal["added", "updated", "removed"]


def _event_key(event: ScheduledEvent) -> tuple[str, str, str, str]:
    """Prefer a provider ID; otherwise use a documented name/country/currency fallback."""
    if event.provider_event_id:
        return ("provider_id", event.source.casefold(), event.provider_event_id, "")
    return ("fallback", event.event_name.strip().casefold(), event.country.strip().casefold(), event.currency.strip().casefold())


@dataclass(frozen=True)
class CalendarChange:
    """One detected difference between two calendar snapshots."""
    change_type: ChangeType
    event_name: str
    previous: ScheduledEvent | None = None
    current: ScheduledEvent | None = None


@dataclass(frozen=True)
class CalendarSyncResult:
    """New calendar snapshot plus an audit-friendly list of detected changes."""
    events: tuple[ScheduledEvent, ...]
    changes: tuple[CalendarChange, ...]

    @property
    def added(self) -> tuple[CalendarChange, ...]:
        return tuple(change for change in self.changes if change.change_type == "added")

    @property
    def updated(self) -> tuple[CalendarChange, ...]:
        return tuple(change for change in self.changes if change.change_type == "updated")

    @property
    def removed(self) -> tuple[CalendarChange, ...]:
        return tuple(change for change in self.changes if change.change_type == "removed")


def sync_calendar(current_events: Sequence[ScheduledEvent], incoming_events: Sequence[ScheduledEvent]) -> CalendarSyncResult:
    """Compare two complete snapshots and return the incoming snapshot."""
    current_by_key = _index_events(current_events, "current")
    incoming_by_key = _index_events(incoming_events, "incoming")
    changes: list[CalendarChange] = []
    for key, new_event in incoming_by_key.items():
        old_event = current_by_key.get(key)
        if old_event is None:
            changes.append(CalendarChange("added", new_event.event_name, current=new_event))
        elif old_event != new_event:
            changes.append(CalendarChange("updated", new_event.event_name, previous=old_event, current=new_event))
    for key, old_event in current_by_key.items():
        if key not in incoming_by_key:
            changes.append(CalendarChange("removed", old_event.event_name, previous=old_event))
    return CalendarSyncResult(events=tuple(incoming_events), changes=tuple(changes))


def sync_calendar_source(
    current_events: Sequence[ScheduledEvent],
    incoming_events: Sequence[ScheduledEvent],
    *,
    source: str,
) -> CalendarSyncResult:
    """Replace one provider snapshot while preserving every other provider's events."""
    normalized_source = source.strip().casefold()
    if not normalized_source:
        raise ValueError("source must not be empty")
    if any(event.source.strip().casefold() != normalized_source for event in incoming_events):
        raise ValueError("Every incoming event must belong to the selected source")

    current_source_events = [event for event in current_events if event.source.strip().casefold() == normalized_source]
    other_source_events = [event for event in current_events if event.source.strip().casefold() != normalized_source]
    source_result = sync_calendar(current_source_events, incoming_events)
    merged_events = sorted([*other_source_events, *source_result.events], key=lambda event: event.scheduled_at)
    return CalendarSyncResult(events=tuple(merged_events), changes=source_result.changes)


def _index_events(events: Sequence[ScheduledEvent], snapshot_name: str) -> dict[tuple[str, str, str, str], ScheduledEvent]:
    indexed: dict[tuple[str, str, str, str], ScheduledEvent] = {}
    for event in events:
        key = _event_key(event)
        if key in indexed:
            raise ValueError(
                f"Duplicate event identity in {snapshot_name} calendar: "
                f"{event.event_name} / {event.country} / {event.currency}. "
                "Stable provider event IDs are needed to distinguish duplicates."
            )
        indexed[key] = event
    return indexed
