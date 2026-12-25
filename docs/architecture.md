# NEXA Architecture / Arquitectura

## English

NEXA is being developed as separated components. The first release does not connect to a broker or an AI provider.

1. **Data ingestion:** adapters for economic calendars, official releases, and news providers. Preserve source, publication time, retrieval time, and revision status.
2. **Normalization:** convert provider payloads into a common event schema while preserving original values and units.
3. **Fundamental analysis:** interpret releases using indicator semantics, consensus, revisions, central-bank reaction functions, and related data.
4. **Asset impact assessment:** produce separate hypotheses for each asset and time horizon, including evidence, uncertainty, and invalidation conditions.
5. **Market validation:** compare hypotheses with price action, volatility, spreads, liquidity, and cross-asset behavior.
6. **Risk and execution:** keep this deterministic and independent. AI must never override hard risk limits.
7. **Audit and evaluation:** store inputs, model/version metadata, outputs, timestamps, and subsequent market outcomes.

### Design principles
- Separate facts, interpretations, and forecasts.
- Cite sources and timestamps.
- Abstain when data is missing, stale, or contradictory.
- Do not equate “above forecast” with “good news” without indicator-specific semantics.
- Never infer a trade from a headline alone.
- Keep credentials outside Git.
- Start with offline tests and historical replay, then demo testing. Live execution is out of scope for v0.1.

## Español

NEXA se desarrollará como componentes separados. La primera versión no se conecta a un bróker ni a un proveedor de IA.

1. **Ingesta:** conectores para calendarios económicos, publicaciones oficiales y noticias. Conservar fuente, hora de publicación, hora de recepción y estado de revisión.
2. **Normalización:** convertir respuestas de proveedores a un esquema común, preservando valores y unidades originales.
3. **Análisis fundamental:** interpretar publicaciones según el indicador, consenso, revisiones, reacción de bancos centrales y datos relacionados.
4. **Impacto por activo:** generar hipótesis separadas por activo y horizonte, con evidencia, incertidumbre y condiciones de invalidación.
5. **Validación de mercado:** contrastar hipótesis con precio, volatilidad, spread, liquidez y comportamiento entre activos.
6. **Riesgo y ejecución:** mantener una capa determinista e independiente. La IA nunca podrá anular límites estrictos de riesgo.
7. **Auditoría:** guardar entradas, versión del modelo, resultados, marcas de tiempo y comportamiento posterior.

### Principios de diseño
- Separar hechos, interpretaciones y proyecciones.
- Registrar fuentes y marcas de tiempo.
- Abstenerse ante datos ausentes, antiguos o contradictorios.
- No confundir “por encima del pronóstico” con “buena noticia” sin conocer el indicador.
- Nunca deducir una operación únicamente de un titular.
- Mantener credenciales fuera de Git.
- Comenzar con pruebas offline e históricas, luego demo. La ejecución real queda fuera de v0.1.
