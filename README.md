# NEXA

**AI-powered fundamental analysis and trading decision system.**

NEXA is an experimental, research-first project exploring how economic releases and market context can be transformed into transparent, structured analysis for MetaTrader 5 workflows.

> **Status:** early development. NEXA does not place trades and does not provide financial advice. The initial release is a data-analysis foundation, not a trading signal generator.

## Goals
- Ingest verified economic releases and relevant news.
- Compare actual results with consensus forecasts and previous readings.
- Separate measured facts from interpretation and market hypotheses.
- Assess possible asset-specific impacts across multiple time horizons.
- Require market confirmation and independent risk checks before any future execution.
- Record inputs and outputs so results can be tested and audited.

## Current scope — v0.1
The first milestone provides a Python library that validates an economic release and calculates the numerical surprise relative to the forecast. It deliberately does **not** infer bullish or bearish direction: the meaning of a higher or lower value depends on the indicator, economic context, and what markets had already priced in.

## Repository layout
~~~text
NEXA/
├── docs/
├── src/nexa/
├── tests/
├── .env.example
├── CONTRIBUTING.md
├── LICENSE
└── pyproject.toml
~~~

## Quick start
Requires Python 3.10 or newer.

~~~bash
python -m venv .venv
~~~

Activate the environment:
- Windows PowerShell: .venv\Scripts\Activate.ps1
- macOS/Linux: source .venv/bin/activate

Install and test:
~~~bash
python -m pip install -e ".[dev]"
pytest
~~~

Example:
~~~python
from nexa import EconomicRelease, analyze_release

release = EconomicRelease(
    event_name="US CPI",
    currency="USD",
    actual="2.7",
    forecast="3.0",
    previous="3.2",
    unit="percent",
)
result = analyze_release(release)
print(result.to_dict())
~~~

## Language / Idioma
- English: this README
- Español: [docs/README.es.md](docs/README.es.md)

## Safety principles
- Never commit broker credentials, API keys, or personal data.
- A single economic release is not enough to justify a trade.
- The initial core reports data differences only; it does not generate orders.
- Any future execution component must have independent risk limits, validation, logging, and demo testing.

See [architecture](docs/architecture.md) and [roadmap](docs/roadmap.md).

## License
MIT License. See [LICENSE](LICENSE).
