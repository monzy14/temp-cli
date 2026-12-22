"""Тесты фабрик-замыканий."""

import pytest
from src.tempseries.factories.transformers import (
    create_station_filter,
    create_temp_range_filter,
    create_date_filter,
    create_celsius_to_fahrenheit,
)

SAMPLE = [
    {"date": "2026-12-01", "temperature": -5.2, "station": "Moscow"},
    {"date": "2026-12-02", "temperature": 0.1, "station": "Moscow"},
    {"date": "2026-12-01", "temperature": 2.5, "station": "Sochi"},
]


def test_station_filter():
    f = create_station_filter("Moscow")
    assert len(f(SAMPLE)) == 2


def test_station_filter_empty():
    f = create_station_filter("Paris")
    assert f(SAMPLE) == []


def test_temp_range_filter():
    f = create_temp_range_filter(-10, 0)
    assert len(f(SAMPLE)) == 1


def test_temp_range_filter_empty():
    f = create_temp_range_filter(100, 200)
    assert f(SAMPLE) == []


def test_date_filter():
    f = create_date_filter("2026-12-01", "2026-12-01")
    assert len(f(SAMPLE)) == 2


def test_celsius_to_fahrenheit():
    f = create_celsius_to_fahrenheit()
    result = f(SAMPLE)
    assert result[0]["temperature"] == pytest.approx(22.64, abs=0.01)


def test_factory_returns_callable():
    assert callable(create_station_filter("Moscow"))
    assert callable(create_temp_range_filter(0, 10))
    assert callable(create_date_filter("2026-01-01", "2026-12-31"))
    assert callable(create_celsius_to_fahrenheit())
