"""Shared pytest setup: repo paths, .env loading, and the `live` / `live_trading` markers.

Live tests are skipped in a plain `pytest` (owner, 2026-09-30: not needed on every run). Run them with `-m live`
(read-only), `-m live_trading`, or all of them with TRADELAB_LIVE_TESTS=1. They use the DEMO account only (anything
else stops the run) and mark every order as a test (label "tl:test", comment "TEST: ...").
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
    if "live" in (config.getoption("-m") or "") or             os.environ.get("TRADELAB_LIVE_TESTS", "").strip().lower() in {"1", "true", "yes", "on"}:
        return
    skip = pytest.mark.skip(reason="live test - run with: pytest -m live, -m live_trading, or TRADELAB_LIVE_TESTS=1")
    for item in items:
        if "live" in item.keywords or "live_trading" in item.keywords:
            item.add_marker(skip)


@pytest.fixture(scope="session")
def root() -> Path:
    return ROOT
