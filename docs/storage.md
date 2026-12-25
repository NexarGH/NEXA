# NEXA local storage

NEXA v0.1 uses SQLite through Python's built-in `sqlite3` module. No database
server, account, API key, or paid service is required.

## What is stored

The first storage version persists the current economic-calendar snapshot:

- event name, country, and currency;
- scheduled date and time, including its timezone offset;
- impact classification and source;
- provider event ID when available.

The database creates a `scheduled_events` table and a time index.

## Basic usage

```python
from pathlib import Path

from nexa.storage import load_stored_calendar, save_calendar

database = Path("data/nexa_data.db")

# Save the complete calendar snapshot.
save_calendar(database, events)

# Read it after restarting NEXA.
events = load_stored_calendar(database)
```

The save operation replaces the complete stored snapshot in one SQLite
transaction. Therefore, callers must pass the merged calendar from all sources,
not only one provider's events. Use `sync_calendar_source` first when updating
one source so events from other sources are preserved.

If the database file does not exist, loading returns an empty list. Saving
creates the parent directory and database automatically.

## Current limitations

This first version does not yet store a change history, source synchronization
status, analysis results, or automatic Google Drive backups. Those are later
steps. A failed download should never be followed by saving an empty calendar;
only save after a source has been fetched, parsed, and synchronized successfully.

The database should live in a local application data folder, not inside a
cloud-synchronized folder while multiple processes may access it.
