"""Application-wide logging configuration."""

import logging
from logging.handlers import RotatingFileHandler

from utils.config import Config


def setup_logging() -> None:
    """Configure console and rotating file loggers."""
    Config.ensure_dirs()

    root = logging.getLogger()
    if root.handlers:
        return

    level = logging.DEBUG if Config.DEBUG else logging.INFO
    root.setLevel(level)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    console = logging.StreamHandler()
    console.setFormatter(formatter)
    root.addHandler(console)

    for path, name in (
        (Config.APP_LOG, "app"),
        (Config.ERROR_LOG, "errors"),
        (Config.CONVERSATIONS_LOG, "conversations"),
    ):
        handler = RotatingFileHandler(
            path, maxBytes=2_000_000, backupCount=5, encoding="utf-8"
        )
        handler.setFormatter(formatter)
        handler.setLevel(logging.ERROR if name == "errors" else logging.INFO)
        logging.getLogger(name).addHandler(handler)
        logging.getLogger(name).propagate = False


def get_logger(name: str = "app") -> logging.Logger:
    return logging.getLogger(name)
