"""results/EVOLUTIONS.md lists every finished climb chain, the first one too (T-92)."""
from datetime import UTC, datetime

from tradelab.evolver.report import evolutions_md
from tradelab.evolver.store import Store


def _chain(i: int) -> dict:
    return {"family": f"fam{i}", "id": f"C-{i:04d}", "base": f"fam{i}@v1", "at": "2026-10-09T19:50:00+00:00",
            "outcome": "nothing", "why": "no evolution", "window": {}, "rounds": [], "evolutions": [],
            "backtests": 1, "from_cells": 0, "hours": 0.0, "ended": "-"}


def test_every_finished_chain_is_listed_including_the_first(tmp_path):
    data = tmp_path / "data"
    for i in range(15):
        Store(data).chain(_chain(i))
    md = evolutions_md(data, now=datetime(2026, 10, 11, tzinfo=UTC))
    assert "## fam0: C-0000 from fam0@v1" in md
    assert md.count("\n## fam") == 15
