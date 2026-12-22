"""Класс-конвейер Pipeline для последовательной обработки записей."""

from typing import Callable, List, Dict, Any, Iterator


class Pipeline:
    """Конвейер: последовательно применяет шаги к списку записей."""

    def __init__(self, steps: List[Callable[[List[Dict[str, Any]]], List[Dict[str, Any]]]] | None = None) -> None:
        self._steps: List[Callable] = list(steps) if steps else []

    def add_step(self, step: Callable) -> "Pipeline":
        """Добавить шаг в конвейер (возвращает self для цепочки)."""
        self._steps.append(step)
        return self

    def run(self, records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Применить все шаги последовательно."""
        data = records
        for step in self._steps:
            data = step(data)
        return data

    def __len__(self) -> int:
        return len(self._steps)

    def __iter__(self) -> Iterator[Callable]:
        return iter(self._steps)

    def __str__(self) -> str:
        return f"Pipeline({len(self._steps)} шагов)"
