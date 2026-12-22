"""Тесты класса-анализатора TemperatureSeries."""

import json
import pytest
from src.tempseries.analyzers.analyzer import TemperatureSeries

SAMPLE = [
    {"date": "2026-12-01", "temperature": -5.2, "station": "Moscow"},
    {"date": "2026-12-02", "temperature": 0.1, "station": "Moscow"},
    {"date": "2026-12-01", "temperature": 2.5, "station": "Sochi"},
]


def test_len():
    s = TemperatureSeries(SAMPLE)
    assert len(s) == 3


def test_str():
    s = TemperatureSeries(SAMPLE)
    assert "3" in str(s)


def test_iter():
    s = TemperatureSeries(SAMPLE)
    assert list(s) == SAMPLE


def test_call_filter():
    s = TemperatureSeries(SAMPLE)
    moscow = s("Moscow")
    assert len(moscow) == 2


def test_call_none():
    s = TemperatureSeries(SAMPLE)
    assert len(s(None)) == 3


def test_stats():
    s = TemperatureSeries(SAMPLE)
    st = s.stats()
    assert st["min"] == -5.2
    assert st["max"] == 2.5
    assert st["count"] == 3


def test_stats_empty():
    s = TemperatureSeries([])
    st = s.stats()
    assert st["count"] == 0


def test_from_json(tmp_path):
    p = tmp_path / "data.json"
    p.write_text(json.dumps(SAMPLE), encoding="utf-8")
    s = TemperatureSeries.from_json(p)
    assert len(s) == 3


def test_from_json_nonexistent():
    with pytest.raises(FileNotFoundError):
        TemperatureSeries.from_json("nonexistent_file_12345.json")


def test_from_csv(tmp_path):
    p = tmp_path / "data.csv"
    p.write_text("date,temperature,station\n2026-12-01,-5.2,Moscow\n", encoding="utf-8")
    s = TemperatureSeries.from_csv(p)
    assert len(s) == 1
    assert s.to_list()[0]["temperature"] == -5.2
