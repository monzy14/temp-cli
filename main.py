#!/usr/bin/env python3
"""CLI-интерфейс обработчика временных рядов температур."""

import argparse
import json
import sys
from pathlib import Path

from src.tempseries import (
    setup_logging,
    TemperatureSeries,
    Pipeline,
    create_station_filter,
    create_temp_range_filter,
    create_date_filter,
    create_celsius_to_fahrenheit,
)
from src.tempseries.decorators.tools import measure_time


@measure_time
def run_process(args, logger):
    """Режим process: фильтрация + сохранение."""
    input_path = Path(args.input)
    if not input_path.exists():
        logger.error("Входной файл не найден: %s", input_path)
        sys.exit(1)

    series = TemperatureSeries.from_json(input_path)
    logger.info("Загружено %d записей из %s", len(series), input_path)

    pipeline = Pipeline()
    if args.station:
        pipeline.add_step(create_station_filter(args.station))
        logger.debug("Добавлен фильтр по станции: %s", args.station)
    if args.min_temp is not None and args.max_temp is not None:
        pipeline.add_step(create_temp_range_filter(args.min_temp, args.max_temp))
        logger.debug("Добавлен фильтр по температуре: [%s, %s]", args.min_temp, args.max_temp)
    if args.start_date and args.end_date:
        pipeline.add_step(create_date_filter(args.start_date, args.end_date))
        logger.debug("Добавлен фильтр по датам: [%s, %s]", args.start_date, args.end_date)
    if args.fahrenheit:
        pipeline.add_step(create_celsius_to_fahrenheit())
        logger.debug("Добавлен преобразователь Цельсий -> Фаренгейт")

    result = pipeline.run(series.to_list())
    logger.info("После обработки осталось %d записей", len(result))

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    logger.info("Результат сохранён в %s", output_path)
    return 0


@measure_time
def run_analyze(args, logger):
    """Режим analyze: статистика по данным."""
    input_path = Path(args.input)
    if not input_path.exists():
        logger.error("Входной файл не найден: %s", input_path)
        sys.exit(1)

    series = TemperatureSeries.from_json(input_path)
    if args.station:
        series = series(args.station)
        logger.info("Отфильтровано по станции %s: %d записей", args.station, len(series))

    stats = series.stats()
    logger.info("Статистика: min=%.2f max=%.2f avg=%.2f count=%d",
                stats["min"], stats["max"], stats["average"], stats["count"])
    print(f"min={stats['min']} max={stats['max']} average={stats['average']} count={stats['count']}")
    return 0


@measure_time
def run_stats(args, logger):
    """Режим stats: сводка по станциям."""
    input_path = Path(args.input)
    if not input_path.exists():
        logger.error("Входной файл не найден: %s", input_path)
        sys.exit(1)

    series = TemperatureSeries.from_json(input_path)
    stations = sorted({r.get("station", "") for r in series})
    for st in stations:
        sub = series(st)
        s = sub.stats()
        logger.info("Станция %s: count=%d avg=%.2f", st, s["count"], s["average"])
        print(f"{st}: count={s['count']} min={s['min']} max={s['max']} avg={s['average']}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Обработчик временных рядов температур",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("-i", "--input", required=True, help="путь к входному JSON-файлу")
    parser.add_argument("-o", "--output", default="data/output.json", help="путь к выходному файлу")
    parser.add_argument("-m", "--mode", required=True, choices=["process", "analyze", "stats"],
                        help="режим работы")
    parser.add_argument("-v", "--verbose", action="store_true", help="подробный вывод (DEBUG)")
    parser.add_argument("--station", help="фильтр по станции")
    parser.add_argument("--min-temp", type=float, help="минимальная температура")
    parser.add_argument("--max-temp", type=float, help="максимальная температура")
    parser.add_argument("--start-date", help="начальная дата (YYYY-MM-DD)")
    parser.add_argument("--end-date", help="конечная дата (YYYY-MM-DD)")
    parser.add_argument("--fahrenheit", action="store_true", help="преобразовать в Фаренгейт")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    logger = setup_logging(verbose=args.verbose)
    logger.info("Запуск утилиты: mode=%s input=%s", args.mode, args.input)

    if args.mode == "process":
        return run_process(args, logger)
    if args.mode == "analyze":
        return run_analyze(args, logger)
    if args.mode == "stats":
        return run_stats(args, logger)
    logger.error("Неизвестный режим: %s", args.mode)
    return 2


if __name__ == "__main__":
    sys.exit(main())
