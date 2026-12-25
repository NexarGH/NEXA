"""Transparent baseline calculations for economic releases."""

from dataclasses import asdict, dataclass
from decimal import Decimal
from typing import Optional

from .models import EconomicRelease


@dataclass(frozen=True)
class ReleaseAnalysis:
    event_name: str
    currency: str
    actual: str
    forecast: str
    previous: Optional[str]
    unit: str
    surprise: str
    surprise_classification: str
    market_direction: str
    decision: str
    explanation: str

    def to_dict(self) -> dict[str, str | None]:
        return asdict(self)


def analyze_release(
    release: EconomicRelease,
    *,
    tolerance: Decimal = Decimal("0.000001"),
) -> ReleaseAnalysis:
    """Calculate actual minus forecast without inventing market direction."""
    if tolerance < 0:
        raise ValueError("tolerance cannot be negative")

    surprise = release.actual_value - release.forecast_value
    if abs(surprise) <= tolerance:
        classification = "in_line"
    elif surprise > 0:
        classification = "above_forecast"
    else:
        classification = "below_forecast"

    previous = (
        str(release.previous_value)
        if release.previous_value is not None
        else None
    )

    return ReleaseAnalysis(
        event_name=release.event_name,
        currency=release.currency.upper(),
        actual=str(release.actual_value),
        forecast=str(release.forecast_value),
        previous=previous,
        unit=release.unit,
        surprise=str(surprise),
        surprise_classification=classification,
        market_direction="not_assessed",
        decision="no_trade",
        explanation=(
            "Baseline v0.1 reports the numerical surprise only. Indicator "
            "semantics, revisions, market expectations, cross-asset context, "
            "liquidity, and price reaction must be evaluated before forming "
            "an asset-specific view. No trading signal is generated."
        ),
    )
