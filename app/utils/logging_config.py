"""Logging configuration for PhishGuard AI."""

from __future__ import annotations

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
from typing import Dict


def configure_logging(config: Dict) -> None:
    log_cfg = config.get("logging", {})
    level_name = str(log_cfg.get("level", "INFO")).upper()
    level = getattr(logging, level_name, logging.INFO)
    log_file = Path(log_cfg.get("file", "logs/phishguard.log"))
    log_file.parent.mkdir(parents=True, exist_ok=True)

    root = logging.getLogger()
    if root.handlers:
        return
    formatter = logging.Formatter(
        log_cfg.get("format", "%(asctime)s - %(name)s - %(levelname)s - %(message)s"),
        datefmt=log_cfg.get("date_format", "%Y-%m-%d %H:%M:%S"),
    )
    file_handler = RotatingFileHandler(
        log_file,
        maxBytes=int(log_cfg.get("max_bytes", 10_485_760)),
        backupCount=int(log_cfg.get("backup_count", 5)),
        encoding="utf-8",
    )
    file_handler.setFormatter(formatter)
    file_handler.setLevel(level)
    root.addHandler(file_handler)

    if log_cfg.get("console_enabled", True):
        console = logging.StreamHandler()
        console.setFormatter(formatter)
        console.setLevel(getattr(logging, str(log_cfg.get("console_level", "INFO")).upper(), logging.INFO))
        root.addHandler(console)
    root.setLevel(level)
