"""Фабрики-замыкания: фильтры и преобразователи временных рядов."""

from typing import Callable, List, Dict, Any


def create_station_filter(station: str) -> Callable[[List[Dict[str, Any]]], List[Dict[str, Any]]]:
    """Создать фильтр по названию станции."""
    def _filter(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        return [r for r in records if r.get("station") == station]
    return _filter


def create_temp_range_filter(min_temp: float, max_temp: float) -> Callable[[List[Dict[str, Any]]], List[Dict[str, Any]]]:
    """Создать фильтр по диапазону температур [min_temp, max_temp]."""
    def _filter(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        return [r for r in records if min_temp <= r.get("temperature", 0) <= max_temp]
    return _filter


def create_date_filter(start_date: str, end_date: str) -> Callable[[List[Dict[str, Any]]], List[Dict[str, Any]]]:
    """Создать фильтр по диапазону дат (строки ISO YYYY-MM-DD)."""
    def _filter(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        return [r for r in records if start_date <= r.get("date", "") <= end_date]
    return _filter


def create_celsius_to_fahrenheit() -> Callable[[List[Dict[str, Any]]], List[Dict[str, Any]]]:
    """Создать преобразователь температур из Цельсия в Фаренгейт."""
    def _transform(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        result = []
        for r in records:
            new_r = dict(r)
            if "temperature" in new_r:
                new_r["temperature"] = round(new_r["temperature"] * 9 / 5 + 32, 2)
            result.append(new_r)
        return result
    return _transform
