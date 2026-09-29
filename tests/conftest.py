"""Shared pytest setup: repo paths, .env loading, and the `live` / `live_trading` markers.

Live tests never run by accident: they are skipped unless selected with `-m live` or `-m live_trading`.
"""
import os
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load_dotenv(path: Path) -> None:
    """Minimal .env reader (KEY=VALUE, # comments). Real environment variables win."""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip())


_load_dotenv(ROOT / ".env")


def pytest_addoption(parser):
    parser.addoption("--broker", default=None, help="live tests: broker profile (default: BROKER from .env)")


def pytest_configure(config):
    config.addinivalue_line("markers", "live: talks to the real broker demo account; read-only (no orders)")
    config.addinivalue_line("markers", "live_trading: places and closes minimum-size orders on a DEMO account")


def pytest_collection_modifyitems(config, items):
    selected = config.getoption("-m") or ""
    if "live" in selected:
        return
    skip = pytest.mark.skip(reason="live test - run with: pytest -m live (or -m live_trading)")
    for item in items:
        if "live" in item.keywords or "live_trading" in item.keywords:
            item.add_marker(skip)


@pytest.fixture(scope="session")
def root() -> Path:
    return ROOT
