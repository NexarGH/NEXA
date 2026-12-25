# Calendar Sync / Sincronización del calendario

## Español

Calendar Sync compara dos fotografías completas del calendario: la versión que NEXA ya tenía y la versión recién recibida.

Detecta tres tipos de cambios:

- **added:** un evento aparece en el calendario nuevo.
- **updated:** un evento existente cambia, por ejemplo, de fecha, hora, impacto o fuente.
- **removed:** un evento que existía ya no aparece en el calendario nuevo.

La función `sync_calendar(current_events, incoming_events)` devuelve el calendario entrante y una lista de cambios. No descarga datos de Internet, no modifica archivos por sí sola y no programa tareas. Esta primera etapa es deliberadamente local y comprobable.

### Identidad del evento

En esta versión, un evento se identifica por nombre, país y moneda. La fecha/hora no forma parte de la identidad: así, mover el CPI del día 13 al 14 se detecta como una modificación, no como la eliminación de un evento y la creación de otro.

Esta regla es una solución inicial. Si una fuente proporciona identificadores estables, NEXA deberá utilizarlos para distinguir eventos con nombres iguales.

### Probarlo

Los archivos `examples/calendar_sync_before.json` y `examples/calendar_sync_after.json` son ejemplos ficticios. El primero contiene CPI y Retail Sales; el segundo mueve la fecha del CPI, retira Retail Sales y añade FOMC Minutes.

Ejecuta las pruebas del proyecto con:

```bash
pytest
```

## English

Calendar Sync compares an existing complete calendar snapshot with a newly received snapshot. It reports added, updated, and removed events and returns the incoming snapshot. This first implementation is local-only: it does not fetch remote data, write files, or schedule recurring jobs.
