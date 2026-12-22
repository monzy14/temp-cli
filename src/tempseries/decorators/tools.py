"""Декораторы для логирования, подсчёта вызовов и измерения времени."""

import functools
import logging
import time
from typing import Callable, Any


def log_calls(func: Callable) -> Callable:
    """Логировать вызов функции и её результат."""
    logger = logging.getLogger("tempseries")

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        logger.debug("[%s] вызов с args=%s kwargs=%s", func.__name__, args, kwargs)
        result = func(*args, **kwargs)
        logger.debug("[%s] результат: %s", func.__name__, result)
        return result

    return wrapper


def count_calls(func: Callable) -> Callable:
    """Считать количество вызовов функции (атрибут wrapper.calls)."""
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.calls += 1  # type: ignore[attr-defined]
        return func(*args, **kwargs)

    wrapper.calls = 0  # type: ignore[attr-defined]
    return wrapper


def measure_time(func: Callable) -> Callable:
    """Измерять время выполнения функции и логировать его."""
    logger = logging.getLogger("tempseries")

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        logger.info("[%s] время выполнения: %.6f сек", func.__name__, elapsed)
        return result

    return wrapper
