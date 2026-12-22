"""Настройка логирования: консоль + файл."""

import logging
from pathlib import Path


def setup_logging(log_file: str = "data/app.log", verbose: bool = False) -> logging.Logger:
    """Настроить логирование в консоль и файл.

    Args:
        log_file: путь к файлу лога.
        verbose: если True — уровень DEBUG, иначе INFO.

    Returns:
        Настроенный логгер.
    """
    log_path = Path(log_file)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("tempseries")
    logger.setLevel(logging.DEBUG if verbose else logging.INFO)
    logger.handlers.clear()

    fmt = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    console = logging.StreamHandler()
    console.setLevel(logging.DEBUG if verbose else logging.INFO)
    console.setFormatter(fmt)

    file_handler = logging.FileHandler(log_path, mode="a", encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(fmt)

    logger.addHandler(console)
    logger.addHandler(file_handler)
    return logger
