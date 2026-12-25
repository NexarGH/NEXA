"""Validated domain models used by the NEXA core."""

from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from typing import Optional


def _to_decimal(value: str | int | float | Decimal, field_name: str) -> Decimal:
    try:
        number = Decimal(str(value))
    except (InvalidOperation, ValueError) as exc:
        raise ValueError(f"{field_name} must be a valid number") from exc
    if not number.is_finite():
        raise ValueError(f"{field_name} must be finite")
    return number


@dataclass(frozen=True)
class EconomicRelease:
    """One economic release. All numeric values must share the same unit."""

    event_name: str
    currency: str
    actual: str | int | float | Decimal
    forecast: str | int | float | Decimal
    previous: Optional[str | int | float | Decimal] = None
    unit: str = ""

    def __post_init__(self) -> None:
        if not self.event_name.strip():
            raise ValueError("event_name cannot be empty")
        if not self.currency.strip():
            raise ValueError("currency cannot be empty")
        _to_decimal(self.actual, "actual")
        _to_decimal(self.forecast, "forecast")
        if self.previous is not None:
            _to_decimal(self.previous, "previous")

    @property
    def actual_value(self) -> Decimal:
        return _to_decimal(self.actual, "actual")

    @property
    def forecast_value(self) -> Decimal:
        return _to_decimal(self.forecast, "forecast")

    @property
    def previous_value(self) -> Optional[Decimal]:
        if self.previous is None:
            return None
        return _to_decimal(self.previous, "previous")
