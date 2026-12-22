"""Класс-анализатор TemperatureSeries с магическими методами и @classmethod."""

import json
import csv
from pathlib import Path
from typing import Iterator, List, Dict, Any


class TemperatureSeries:
    """Коллекция записей о температуре с методами анализа."""

    def __init__(self, records: List[Dict[str, Any]] | None = None) -> None:
        self._records: List[Dict[str, Any]] = list(records) if records else []

    @classmethod
    def from_json(cls, path: str | Path) -> "TemperatureSeries":
        """Альтернативный конструктор: загрузить из JSON-файла."""
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return cls(data)

    @classmethod
    def from_csv(cls, path: str | Path) -> "TemperatureSeries":
        """Альтернативный конструктор: загрузить из CSV-файла."""
        records: List[Dict[str, Any]] = []
        with open(path, "r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                records.append({
                    "date": row["date"],
                    "temperature": float(row["temperature"]),
                    "station": row.get("station", ""),
                })
        return cls(records)

    def __len__(self) -> int:
        return len(self._records)

    def __str__(self) -> str:
        return f"TemperatureSeries({len(self._records)} записей)"

    def __iter__(self) -> Iterator[Dict[str, Any]]:
        return iter(self._records)

    def __call__(self, station: str | None = None) -> "TemperatureSeries":
        """Поиск: вернуть новый TemperatureSeries, отфильтрованный по станции."""
        if station is None:
            return TemperatureSeries(self._records)
        filtered = [r for r in self._records if r.get("station") == station]
        return TemperatureSeries(filtered)

    def stats(self) -> Dict[str, float]:
        """Статистика: min, max, average по температурам."""
        temps = [r["temperature"] for r in self._records if "temperature" in r]
        if not temps:
            return {"min": 0.0, "max": 0.0, "average": 0.0, "count": 0}
        return {
            "min": min(temps),
            "max": max(temps),
            "average": round(sum(temps) / len(temps), 2),
            "count": len(temps),
        }

    def to_list(self) -> List[Dict[str, Any]]:
        """Вернуть копию списка записей."""
        return [dict(r) for r in self._records]
