"""Фабрики-замыкания для фильтрации и преобразования данных."""

from .transformers import (
    create_station_filter,
    create_temp_range_filter,
    create_date_filter,
    create_celsius_to_fahrenheit,
)

__all__ = [
    "create_station_filter",
    "create_temp_range_filter",
    "create_date_filter",
    "create_celsius_to_fahrenheit",
]
