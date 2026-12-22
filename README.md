# temp-cli

Утилита для работы с временными рядами температур. Читает JSON, умеет фильтровать по станции, температуре и датам, переводить Цельсий в Фаренгейт и считать статистику.

Сделал в рамках курса «Программирование на Python» (1 семестр).

Автор: Головнин Максим, группа ИТ-1

## Что умеет

- Читает данные из JSON (`date`, `temperature`, `station`)
- Фильтрует по станции, диапазону температур и датам
- Переводит °C в °F
- Считает min / max / среднее
- Показывает сводку по станциям
- Пишет лог в консоль и в `data/app.log`

## Как запустить

Сначала поставить зависимости:

```bash
pip3 install -r requirements.txt
```

Потом запускать:

```bash
python3 main.py --help
python3 main.py -i data/input.json --mode process --station Moscow -o data/output.json
python3 main.py -i data/input.json --mode analyze --station Moscow
python3 main.py -i data/input.json --mode stats
python3 main.py -i data/input.json --mode process -v
```

## Аргументы

| Аргумент | Что делает |
|---|---|
| `-i, --input` | входной JSON (обязательно) |
| `-o, --output` | куда сохранить результат (по умолчанию `data/output.json`) |
| `-m, --mode` | режим: `process`, `analyze` или `stats` |
| `-v, --verbose` | включает DEBUG-логи |
| `--station` | фильтр по станции |
| `--min-temp`, `--max-temp` | диапазон температур |
| `--start-date`, `--end-date` | диапазон дат |
| `--fahrenheit` | перевести в Фаренгейт |

## Формат данных

`data/input.json` — просто список словарей:

```json
[
  {"date": "2026-12-01", "temperature": -5.2, "station": "Moscow"},
  {"date": "2026-12-02", "temperature": -3.8, "station": "Moscow"}
]
```

## Тесты и покрытие

```bash
python3 -m pytest tests/ -v
python3 -m coverage run -m pytest tests/
python3 -m coverage report -m
```

Сейчас 24 теста, покрытие 84%.

## Профилирование

```bash
python3 -m cProfile -s cumulative main.py -i data/input.json --mode process -o data/output.json
```

## Структура

```
temp-cli/
├── main.py
├── data/input.json
├── src/tempseries/
│   ├── factories/
│   ├── decorators/
│   ├── analyzers/
│   ├── pipeline/
│   └── logger.py
└── tests/
```

Репозиторий: https://github.com/monzy14/temp-cli