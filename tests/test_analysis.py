from decimal import Decimal

import pytest

from nexa import EconomicRelease, analyze_release


def test_release_above_forecast_has_no_market_signal():
    release = EconomicRelease(
        event_name="US CPI",
        currency="USD",
        actual="3.2",
        forecast="3.0",
        previous="3.1",
        unit="percent",
    )
    result = analyze_release(release)
    assert result.surprise == "0.2"
    assert result.surprise_classification == "above_forecast"
    assert result.market_direction == "not_assessed"
    assert result.decision == "no_trade"


def test_release_below_forecast():
    release = EconomicRelease(
        event_name="US CPI",
        currency="USD",
        actual="2.7",
        forecast="3.0",
    )
    result = analyze_release(release)
    assert result.surprise == "-0.3"
    assert result.surprise_classification == "below_forecast"


def test_release_in_line_with_forecast_within_tolerance():
    release = EconomicRelease(
        event_name="Retail sales",
        currency="USD",
        actual="1.0000001",
        forecast="1.0",
    )
    assert analyze_release(release).surprise_classification == "in_line"


def test_empty_event_name_is_rejected():
    with pytest.raises(ValueError, match="event_name"):
        EconomicRelease(event_name=" ", currency="USD", actual="1", forecast="1")


def test_non_numeric_value_is_rejected():
    with pytest.raises(ValueError, match="actual"):
        EconomicRelease(event_name="US CPI", currency="USD", actual="unknown", forecast="3.0")


def test_negative_tolerance_is_rejected():
    release = EconomicRelease(event_name="US CPI", currency="USD", actual="3", forecast="3")
    with pytest.raises(ValueError, match="tolerance"):
        analyze_release(release, tolerance=Decimal("-0.01"))
