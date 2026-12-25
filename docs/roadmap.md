# NEXA Roadmap / Hoja de ruta

## v0.1 — Foundation / Fundamentos (current)
- [x] Create repository and initial documentation / Crear repositorio y documentación inicial.
- [x] Define economic-release data model / Definir modelo de publicación económica.
- [x] Calculate actual-versus-forecast surprise / Calcular diferencia entre dato real y pronóstico.
- [x] Add baseline unit tests / Añadir pruebas unitarias iniciales.
- [ ] Run tests locally and in CI / Ejecutar pruebas localmente y en CI.

## v0.2 — Data ingestion / Ingesta de datos
- [ ] Evaluate reputable economic-calendar and official data sources.
- [ ] Define source attribution, timestamps, revisions, and data-quality checks.
- [ ] Add provider adapters without committing API credentials.
- [ ] Preserve raw payloads where licensing permits.

## v0.3 — Fundamental context / Contexto fundamental
- [ ] Define indicator-specific semantics for CPI, employment, GDP, and policy rates.
- [ ] Include forecast dispersion and previous-release revisions when available.
- [ ] Add structured evidence and uncertainty reports.
- [ ] Abstain when evidence is incomplete or contradictory.

## v0.4 — Asset impact / Impacto por activo
- [ ] Define asset-specific causal hypotheses and competing scenarios.
- [ ] Separate immediate, short-term, and medium-term horizons.
- [ ] Record invalidation conditions and calibrate confidence.
- [ ] Evaluate historical outcomes without look-ahead bias.

## v0.5 — Market validation / Validación de mercado
- [ ] Add price, volatility, spread, liquidity, and cross-asset context.
- [ ] Compare predicted scenarios with observed reactions.
- [ ] Build historical replay and evaluation tools.

## Later — MT5 integration / Integración con MT5
- [ ] Specify a versioned and authenticated message contract.
- [ ] Add a read-only MT5 prototype.
- [ ] Add independent risk controls and demo-only execution tests.
- [ ] Consider live execution only after extensive validation and explicit configuration.
