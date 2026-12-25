# BLS Calendar Source / Fuente del calendario BLS

## Español

NEXA incorpora su primer conector externo: el calendario iCalendar (ICS) público de la Oficina de Estadísticas Laborales de Estados Unidos (BLS).

- URL oficial: https://www.bls.gov/schedule/news_release/bls.ics
- No requiere API key ni suscripción.
- El BLS indica que su calendario incluye la mayoría de sus publicaciones nacionales programadas y se actualiza cuando es necesario.
- Los horarios publicados por BLS están expresados en hora del Este (Eastern Time); el archivo ICS contiene la información de zona horaria que NEXA conserva.
- El conector conserva el UID del evento como `provider_event_id`, que permite identificar el mismo evento aunque cambie su fecha.
- Solo clasificamos como `high` tres familias claramente identificables: CPI, Employment Situation y PPI. Los demás quedan como `unknown` hasta que exista una clasificación documentada.

Uso desde Python:

```python
from nexa import fetch_bls_calendar

events = fetch_bls_calendar()
for event in events:
    print(event.event_name, event.scheduled_at, event.provider_event_id)
```

Este conector solo descarga y normaliza. No guarda automáticamente el resultado ni sustituye el calendario vigente. El siguiente paso será conectar la descarga con Calendar Sync y guardar la instantánea de forma segura.

## Limitaciones

BLS no representa todo el calendario macroeconómico de Estados Unidos: no incluye todas las publicaciones de BEA, Census, la Reserva Federal u otras agencias. Esta integración es la primera fuente oficial, no un calendario completo de mercado. No inventamos pronósticos, datos anteriores ni resultados reales; el feed aporta principalmente fechas y horas.

## English

NEXA's first external calendar adapter reads the public BLS iCalendar feed. It requires no API key, preserves provider UIDs, retains timezone-aware release times, and deliberately labels only clearly recognized CPI, Employment Situation, and PPI releases as high impact. It is one official source, not a complete market calendar.
