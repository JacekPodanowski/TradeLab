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
    parser.addoption("--fast", action="store_true", help="skip the slow tests (tests/slow_tests.txt); for quick loops only")
    parser.addoption("--broker", default=None, help="live tests: broker profile (default: BROKER from .env)")


def pytest_configure(config):
    config.addinivalue_line("markers", "live: talks to the real broker demo account; read-only (no orders)")
    config.addinivalue_line("markers", "slow: takes 10 s or more (listed in tests/slow_tests.txt)")
    config.addinivalue_line("markers", "live_trading: places and closes minimum-size orders on a DEMO account")


def _slow_names() -> set[str]:
    """tests/slow_tests.txt: one `path::test_name` per line (a parametrized test: its name without the `[...]`)."""
    f = Path(__file__).with_name("slow_tests.txt")
    if not f.exists():
        return set()
    return {ln.strip() for ln in f.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")}


def pytest_collection_modifyitems(config, items):
    # Slow tests are marked (--fast drops them). Not started first: they spawn their own processes, and eight of them at once is slower.
    slow = _slow_names()
    for it in items:
        if it.nodeid.split("[")[0] in slow:
            it.add_marker(pytest.mark.slow)
    if config.getoption("--fast"):
        items[:] = [it for it in items if "slow" not in it.keywords]
    if "live" in (config.getoption("-m") or "") or             os.environ.get("TRADELAB_LIVE_TESTS", "").strip().lower() in {"1", "true", "yes", "on"}:
        return
    skip = pytest.mark.skip(reason="live test - run with: pytest -m live, -m live_trading, or TRADELAB_LIVE_TESTS=1")
    for item in items:
        if "live" in item.keywords or "live_trading" in item.keywords:
            item.add_marker(skip)


@pytest.fixture(scope="session")
def root() -> Path:
    return ROOT


@pytest.fixture(autouse=True)
def _cli_answers_here(monkeypatch):
    """The CLI answers from this machine's files in tests, even on a PC whose .env points at the VPS (cli._on_vps;
    tests/unit/test_cli_vps.py unsets it to test that routing)."""
    monkeypatch.setenv("TRADELAB_LOCAL", "1")


LAB_ENV = ("LAB_MODE", "LAB_URL", "LAB_VPS_HOST", "LAB_API_PORT", "LAB_TOKEN")


@pytest.fixture(autouse=True)
def _not_the_lab(monkeypatch, tmp_path_factory):
    """Tests see a plain machine, also when the nightly run is inside a Lab container (T-188): no LAB_MODE=vps or
    link to the VPS from its environment, and no real WebHarvester (/harvester, the runner's live state.json).
    A test that needs one sets it with monkeypatch."""
    for k in LAB_ENV:
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setenv("TRADELAB_HARVESTER", str(tmp_path_factory.getbasetemp() / "no-harvester"))
