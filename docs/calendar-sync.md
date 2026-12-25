# BLS Calendar Sync / Sincronización del calendario BLS

## Español

NEXA puede descargar el calendario oficial BLS y compararlo con la instantánea que ya tiene, sin afectar eventos de otras fuentes.

```python
from nexa.bls_calendar import sync_bls_calendar

result = sync_bls_calendar(current_events)
for change in result.changes:
    print(change.change_type, change.event_name)

updated_calendar = result.events
```

La función descarga y valida el feed ICS, compara únicamente los eventos cuya fuente es `bls_ics` y devuelve el calendario combinado. Conserva intactos los eventos de otras fuentes y sustituye solo el bloque BLS.

Los cambios se clasifican como `added`, `updated` y `removed`. La identidad de los eventos BLS usa su UID oficial, por lo que un cambio de fecha no se confunde con un evento nuevo.

**Seguridad ante errores:** si la descarga o el análisis del ICS falla, la función lanza un error y no devuelve una instantánea parcial. El programa que la invoque debe conservar el calendario anterior. Esta función todavía no escribe en disco ni programa sincronizaciones automáticas.

También existe `sync_calendar_source(current_events, incoming_events, source=...)` para sincronizar una fuente con datos ya descargados. El parámetro `source` explícito permite que una instantánea entrante vacía retire solo los eventos de esa fuente.

## English

The BLS integration fetches and validates the official ICS feed, compares only BLS-owned events, and merges the result while preserving events from every other provider. Fetch or parsing failures raise an error and do not produce a partial snapshot. Persistence and scheduling are not included yet.
