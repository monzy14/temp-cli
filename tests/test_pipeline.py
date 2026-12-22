"""Тесты класса-конвейера Pipeline."""

import pytest
from src.tempseries.pipeline.processor import Pipeline
from src.tempseries.factories.transformers import (
    create_station_filter,
    create_temp_range_filter,
    create_celsius_to_fahrenheit,
)

SAMPLE = [
    {"date": "2026-12-01", "temperature": -5.2, "station": "Moscow"},
    {"date": "2026-12-02", "temperature": 0.1, "station": "Moscow"},
    {"date": "2026-12-01", "temperature": 2.5, "station": "Sochi"},
]


def test_pipeline_empty():
    p = Pipeline()
    assert p.run(SAMPLE) == SAMPLE


def test_pipeline_one_step():
    p = Pipeline([create_station_filter("Moscow")])
    assert len(p.run(SAMPLE)) == 2


def test_pipeline_chain():
    p = Pipeline()
    p.add_step(create_station_filter("Moscow")).add_step(create_temp_range_filter(-10, 0))
    assert len(p.run(SAMPLE)) == 1


def test_pipeline_len():
    p = Pipeline([create_station_filter("Moscow")])
    assert len(p) == 1


def test_pipeline_iter():
    p = Pipeline()
    p.add_step(create_station_filter("Moscow"))
    assert len(list(p)) == 1


def test_pipeline_str():
    p = Pipeline([create_station_filter("Moscow")])
    assert "1" in str(p)


def test_pipeline_empty_input():
    p = Pipeline([create_station_filter("Moscow")])
    assert p.run([]) == []
