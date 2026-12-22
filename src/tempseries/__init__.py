"""Пакет tempseries — обработчик временных рядов температур."""

from .logger import setup_logging
from .analyzers.analyzer import TemperatureSeries
from .pipeline.processor import Pipeline
from .factories.transformers import (
    create_station_filter,
    create_temp_range_filter,
    create_date_filter,
    create_celsius_to_fahrenheit,
)
from .decorators.tools import log_calls, count_calls, measure_time

__version__ = "1.0.0"

__all__ = [
    "setup_logging",
    "TemperatureSeries",
    "Pipeline",
    "create_station_filter",
    "create_temp_range_filter",
    "create_date_filter",
    "create_celsius_to_fahrenheit",
    "log_calls",
    "count_calls",
    "measure_time",
    "__version__",
]
