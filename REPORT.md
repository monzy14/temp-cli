# Отчёт по итоговому проекту: temp-cli

## 1. Кто и что

- Проект: `temp-cli` — консольная утилита для обработки температурных данных
- Предметная область: обработка временных рядов (температуры)
- Автор: Головнин Максим
- Группа: ИТ-1
- Репозиторий: https://github.com/monzy14/temp-cli
- Дата: 23.12.2026

---

## 2. Что делает проект

Короче, есть JSON-файл с записями вида `{date, temperature, station}`. Утилита читает его, может фильтровать по станции, диапазону температур и датам, переводить Цельсий в Фаренгейт и считать статистику (min, max, среднее). Ещё есть режим, который просто выводит сводку по всем станциям.

Данные обрабатываются такие:

| Поле | Тип | Что это |
|---|---|---|
| `date` | `str` | дата в формате `YYYY-MM-DD` |
| `temperature` | `float` | температура в °C |
| `station` | `str` | название станции |

Формат выбрал JSON, потому что там сразу и строки, и числа, и вообще с ним удобно работать через стандартный `json`.

Пример входного файла:

```json
[
  {"date": "2026-12-01", "temperature": -5.2, "station": "Moscow"},
  {"date": "2026-12-02", "temperature": -3.8, "station": "Moscow"}
]
```

---

## 3. Как устроено

Разбил на пакет `src/tempseries`:

```
temp-cli/
├── main.py
├── data/input.json
├── src/tempseries/
│   ├── __init__.py
│   ├── logger.py
│   ├── factories/transformers.py
│   ├── decorators/tools.py
│   ├── analyzers/analyzer.py
│   └── pipeline/processor.py
└── tests/
```

Что где:

| Модуль | Зачем |
|---|---|
| `factories/` | 4 фабрики-замыкания: фильтр по станции, по температуре, по датам и перевод °C→°F |
| `decorators/` | `@log_calls`, `@count_calls` и свой `@measure_time` |
| `analyzers/` | класс `TemperatureSeries` — там магические методы (`__len__`, `__str__`, `__call__`, `__iter__`) и два `@classmethod` (`from_json`, `from_csv`) |
| `pipeline/` | класс `Pipeline`, который прогоняет данные через цепочку шагов |
| `logger.py` | настройка `logging` — пишет и в консоль, и в файл |
| `main.py` | CLI на `argparse` |
| `tests/` | 24 юнит-теста |

CLI-аргументы:

| Аргумент | Тип | Что делает |
|---|---|---|
| `-i, --input` | `str` | входной файл |
| `-o, --output` | `str` | выходной файл |
| `-m, --mode` | `str` | `process` / `analyze` / `stats` |
| `-v, --verbose` | флаг | DEBUG-логи |
| `--station` | `str` | фильтр по станции |
| `--min-temp`, `--max-temp` | `float` | диапазон температур |
| `--start-date`, `--end-date` | `str` | диапазон дат |
| `--fahrenheit` | флаг | перевод в °F |
---

## 4. Тесты

Написал 24 теста через `pytest`. Покрыл фабрики, класс-анализатор и конвейер, плюс граничные случаи (пустой список, несуществующий файл и т.д.).

Запуск:

```bash
python3 -m pytest tests/ -v
```

Результат: `24 passed in 0.67s`.

Покрытие через `coverage`:

```bash
python3 -m coverage run -m pytest tests/
python3 -m coverage report -m
```

Вышло **84%**. Полный вывод:

```
Name                                          Stmts   Miss  Cover   Missing
---------------------------------------------------------------------------
src/tempseries/__init__.py                        7      0   100%
src/tempseries/analyzers/__init__.py              2      0   100%
src/tempseries/analyzers/analyzer.py             38      0   100%
src/tempseries/decorators/__init__.py             2      0   100%
src/tempseries/decorators/tools.py               30     23    23%   11-20, 25-31, 36-46
src/tempseries/factories/__init__.py              2      0   100%
src/tempseries/factories/transformers.py         23      0   100%
src/tempseries/logger.py                         18     15    17%   17-39
src/tempseries/pipeline/__init__.py               2      0   100%
src/tempseries/pipeline/processor.py             18      0   100%
tests/__init__.py                                 0      0   100%
tests/test_analyzers.py                          44      0   100%
tests/test_factories.py                          27      0   100%
tests/test_pipeline.py                           27      0   100%
---------------------------------------------------------------------------
TOTAL                                           240     38    84%
```

Логгер и декораторы не тестировал отдельно, потому что для них нужна настройка логирования, а тесты получились бы слишком громоздкими. Но в целом 84% хватает.

---

## 5. Профилирование

### cProfile

```bash
python3 -m cProfile -s cumulative main.py -i data/input.json --mode process -o data/output.json
```

Получилось `36787 function calls (35770 primitive calls) in 0.242 seconds`.

Топ-5:

| Функция | Вызовов | Время, сек |
|---|---|---|
| `__init__.py:1(<module>)` | 12 | 0.283 |
| `{built-in method builtins.exec}` | 45/1 | 0.242 |
| `main.py:1(<module>)` | 1 | 0.242 |
| `_bootstrap.py:1360(_find_and_load)` | 66/5 | 0.224 |
| `posix.stat` | 338 | 0.129 |

### timeit

Гонял по 1000 циклов:

| Что мерил | Время |
|---|---|
| фильтр по станции (`create_station_filter`) | 585 nsec |
| перевод °C→°F (`create_celsius_to_fahrenheit`) | 5.2 usec |

### Сравнение режимов

| Режим | Время |
|---|---|
| `process` | 276 ms |
| `analyze` | 276 ms |
| `stats` | 273 ms |

### Что тормозит и что можно улучшить

По сути, почти всё время уходит не на обработку, а на запуск самого Python и импорт модулей (из 276 мс полезной работы — единицы миллисекунд). Сами фильтры работают за микросекунды.

Если данных станет много и запросы будут повторяться, можно кэшировать результат через `functools.lru_cache` или сделать индекс по станциям (`dict[str, list]`), чтобы не бегать по всему списку каждый раз.

---

## 6. Выводы

**Что получилось:**
- 4 фабрики-замыкания, 3 декоратора, класс с магическими методами и `@classmethod`, конвейер.
- CLI с 3 режимами и нормальными аргументами.
- Логирование в консоль + файл, поддержка `--verbose`.
- 24 теста, покрытие 84%, профилирование сделано.

**С чем были проблемы:**
- Импорты пришлось настраивать так, чтобы `main.py` запускался из корня проекта (пакет `src.tempseries`).
- Логгер и декораторы не покрыл тестами полностью — не хватило времени.

**Что можно сделать дальше:**
- Подключить `from_csv` к CLI (метод уже есть).
- Прикрутить GitHub Actions для автозапуска тестов.
- Сделать `pyproject.toml`, чтобы ставилось через `pip install -e .`.

---

## Приложение А. Примеры команд

```bash
python3 main.py --help
python3 main.py -i data/input.json --mode process --station Moscow -o data/output.json
python3 main.py -i data/input.json --mode analyze --station Moscow
python3 main.py -i data/input.json --mode stats
python3 main.py -i data/input.json --mode process -v
```

## Приложение Б. Лог

```
[2026-12-22 13:26:09] [INFO] Запуск утилиты: mode=process input=data/input.json
[2026-12-22 13:26:09] [INFO] Загружено 9 записей из data/input.json
[2026-12-22 13:26:09] [INFO] После обработки осталось 9 записей
[2026-12-22 13:26:09] [INFO] Результат сохранён в data/output.json
[2026-12-22 13:26:09] [INFO] [run_process] время выполнения: 0.009970 сек
```

## Приложение В. Коммиты

```
* fc9dbb6 docs: add README, report, presentation and demo script
* d0b9673 test: add 24 unit tests for factories, analyzer, pipeline
* bd93792 feat: add CLI with process/analyze/stats modes
* 5bb44d4 feat: add factories, decorators, analyzer and pipeline
* cdf12da chore: initial project structure
```
