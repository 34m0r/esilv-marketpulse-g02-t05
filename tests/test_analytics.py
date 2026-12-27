import pytest

from analytics import (
    calculate_average_close,
    calculate_period_return,
    calculate_relative_performance,
)


def test_calculate_relative_performance_nominal():
    resultat = calculate_relative_performance(21.0, 10.0)
    assert resultat == 12.0


def test_calculate_period_return_known_value():
    prices = [
        {"date": "2026-01-02", "ticker": "AAPL", "close": 100.0},
        {"date": "2026-01-03", "ticker": "AAPL", "close": 110.0},
        {"date": "2026-01-04", "ticker": "AAPL", "close": 121.0},
    ]
    resultat = calculate_period_return(prices)
    assert resultat == pytest.approx(21.0)


def test_calculate_period_return_single_observation():
    prices = [{"date": "2026-01-02", "ticker": "AAPL", "close": 100.0}]
    resultat = calculate_period_return(prices)
    assert resultat == 0.0


def test_calculate_period_return_empty_series():
    with pytest.raises(ValueError):
        calculate_period_return([])


def test_calculate_average_close_known_value():
    prices = [
        {"date": "2026-01-02", "ticker": "AAPL", "close": 100.0},
        {"date": "2026-01-03", "ticker": "AAPL", "close": 110.0},
        {"date": "2026-01-04", "ticker": "AAPL", "close": 121.0},
    ]
    resultat = calculate_average_close(prices)
    assert resultat == pytest.approx(110.333333)


def test_calculate_period_return_unsorted_dates():
    prices = [
        {"date": "2026-01-04", "ticker": "AAPL", "close": 121.0},
        {"date": "2026-01-02", "ticker": "AAPL", "close": 100.0},
    ]
    resultat = calculate_period_return(prices)
    assert resultat == pytest.approx(21.0)
