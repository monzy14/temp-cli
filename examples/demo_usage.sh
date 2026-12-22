#!/usr/bin/env bash
# Демонстрация работы утилиты temp-cli
set -e

python main.py --help
python main.py -i data/input.json --mode process --station Moscow -o data/output.json
python main.py -i data/input.json --mode analyze --station Moscow
python main.py -i data/input.json --mode stats
python main.py -i data/input.json --mode process -v
