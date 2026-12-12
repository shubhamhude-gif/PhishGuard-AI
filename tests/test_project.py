"""Project structure and configuration sanity tests."""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

PROJECT_ROOT = Path(__file__).parent.parent


def test_project_structure():
    essential_dirs = [
        "app",
        "app/engines",
        "app/services",
        "app/routes",
        "app/db",
        "models",
        "data",
        "tests",
        "scripts",
        "docs",
        "demo",
    ]
    for dir_name in essential_dirs:
        dir_path = PROJECT_ROOT / dir_name
        assert dir_path.is_dir(), f"Directory '{dir_name}' should exist"


def test_config_file_exists():
    assert (PROJECT_ROOT / "config.yaml").is_file()


def test_requirements_file_exists():
    assert (PROJECT_ROOT / "requirements.txt").is_file()


def test_readme_exists():
    assert (PROJECT_ROOT / "README.md").is_file()


def test_schema_sql_exists():
    assert (PROJECT_ROOT / "app" / "db" / "schema.sql").is_file()


def test_config_loads_and_has_required_sections():
    with open(PROJECT_ROOT / "config.yaml", "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)
    assert config is not None
    for section in ("app", "models", "security", "threat_scoring"):
        assert section in config, f"config.yaml missing '{section}' section"


def test_no_obvious_placeholders_in_config():
    with open(PROJECT_ROOT / "config.yaml", "r", encoding="utf-8") as f:
        text = f.read()
    assert "TODO" not in text
