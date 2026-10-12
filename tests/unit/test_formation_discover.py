"""The formation-discovery scan (formations/discover.py): the large-move label without lookahead, the fixed seed,
one ledger trial per candidate (never twice), the scans due and the knowledge lane's task."""
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pytest

from tradelab.evidence import Ledger
from tradelab.formations import discover as dc
from tradelab.strategy.series import BarSeries

UTC = timezone.utc
NOW = datetime(2026, 10, 12, tzinfo=UTC)


def walk(n: int, seed: int = 1) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """(time, high, low, close) of a random walk on H1 bars from 2017."""
    rng = np.random.default_rng(seed)
    close = 100 + np.cumsum(rng.normal(0, 1, n))
    t = datetime(2017, 1, 2, tzinfo=UTC).timestamp() + 3600 * np.arange(n)
    return t, close + 0.6, close - 0.6, close


@pytest.fixture(scope="module")
def bars() -> BarSeries:
    t, h, lo, c = walk(3000)
    return BarSeries.from_arrays("H1", t, c, h, lo, c)


def test_label_uses_only_bars_after_the_path():
    t, h, lo, c = walk(400)
    a = dc.atr(h, lo, c)
    lab = dc.labels(c, a, horizon=6, move_atr=2.0)
    c2 = c.copy()
    c2[200 + 7:] += 50.0                               # every bar after t + horizon changes
    assert np.array_equal(dc.labels(c2, dc.atr(h, lo, c2), 6, 2.0)[:201], lab[:201], equal_nan=True)
    c3 = c.copy()
    c3[200 + 6] = c[200] + 10 * a[200]                 # the bar at t + horizon decides t's label
    assert dc.labels(c3, a, 6, 2.0)[200] == 1.0
    assert np.isnan(lab[-6:]).all()                    # no future: unknown, never 0


def test_path_uses_no_bar_after_t():
    t, h, lo, c = walk(400)
    x = dc.paths(c, dc.atr(h, lo, c), 12)
    c2, h2, lo2 = c.copy(), h.copy(), lo.copy()
    c2[251:] += 30.0
    h2[251:] += 30.0
    lo2[251:] += 30.0
    x2 = dc.paths(c2, dc.atr(h2, lo2, c2), 12)
    assert np.array_equal(x[:251], x2[:251], equal_nan=True)
    assert np.isnan(x[:11]).all() and not np.isnan(x[20]).any()


def test_events_are_episodes():
    ev = dc.episodes(np.ones(20, dtype=bool), 6)
    assert ev.tolist() == [0, 7, 14]


def test_same_seed_same_clusters(bars):
    s = dc.Scan("NAS100", "H1")
    a = dc.scan_bars(s, bars.time, bars.high, bars.low, bars.close)
    b = dc.scan_bars(s, bars.time, bars.high, bars.low, bars.close)
    assert a["candidates"] and [c.fingerprint for c in a["candidates"]] == [c.fingerprint for c in b["candidates"]]
    assert [c.members for c in a["candidates"]] == [c.members for c in b["candidates"]]
    assert sum(c.members for c in a["candidates"]) == a["events"]
    assert {c.direction for c in a["candidates"]} == {"up", "down"}


def test_kmeans_finds_planted_groups():
    rng = np.random.default_rng(3)
    x = np.vstack([rng.normal(-5, 0.1, (60, 3)), rng.normal(5, 0.1, (40, 3))])
    cen, lab = dc.kmeans(x, 2)
    assert np.bincount(lab).tolist() == [60, 40]       # the bigger cluster first
    assert cen[0][0] < 0 < cen[1][0]


def test_every_candidate_counted_once(tmp_path: Path, bars):
    s = dc.Scan("NAS100", "H1")
    rec = dc.run(tmp_path, tmp_path / "data", s, NOW, bars=bars)
    rows = Ledger(tmp_path / "data").pool("formations")
    assert len(rows) == len(rec["candidates"]) == rec["counted_now"] == rec["pool_trials"] > 0
    assert all(r["p"] is None and r["discovery"] is False and r["scan"] == s.id for r in rows)
    assert {r["subject"] for r in rows} == {c["id"] for c in rec["candidates"]}
    again = dc.run(tmp_path, tmp_path / "data", s, NOW, bars=bars)
    assert again["counted_now"] == 0 and len(Ledger(tmp_path / "data").pool("formations")) == len(rows)
    assert (tmp_path / "results" / "formations" / "discover" / f"{s.id}.md").exists()


def test_due_scans(tmp_path: Path, bars):
    (tmp_path / "control").mkdir()
    (tmp_path / "control" / "discover.yaml").write_text("scans:\n  - {symbol: NAS100, tf: H1}\n  - {symbol: X}\n")
    have = lambda sym: True                            # noqa: E731
    due = dc.due(tmp_path, tmp_path / "data", NOW.date(), have)
    assert [s.id for s in due] == [dc.Scan("NAS100", "H1").id]               # the bad line skipped
    assert dc.due(tmp_path, tmp_path / "data", NOW.date(), lambda sym: False) == []
    dc.run(tmp_path, tmp_path / "data", due[0], NOW, bars=bars)
    assert dc.due(tmp_path, tmp_path / "data", NOW.date(), have) == []


def test_a_param_is_a_new_scan():
    assert dc.Scan("NAS100", "H1").id != dc.Scan("NAS100", "H1", move_atr=2.5).id


def test_failed_scan_is_retried_next_day(tmp_path: Path, monkeypatch):
    (tmp_path / "control").mkdir()
    (tmp_path / "control" / "discover.yaml").write_text("scans:\n  - {symbol: NAS100, tf: H1}\n")
    monkeypatch.setattr(dc, "run", lambda *a, **k: (_ for _ in ()).throw(RuntimeError("no bars")))
    said = dc.task(str(tmp_path), str(tmp_path / "data"), "NAS100", "H1", {}, NOW.isoformat())
    assert "error" in said
    have = lambda sym: True                            # noqa: E731
    assert dc.due(tmp_path, tmp_path / "data", NOW.date(), have) == []
    assert len(dc.due(tmp_path, tmp_path / "data", datetime(2026, 10, 13).date(), have)) == 1


def test_knowledge_lane_takes_a_due_scan(tmp_path: Path, monkeypatch):
    from tradelab.research.planners import KnowledgePlanner
    monkeypatch.setattr(dc, "due", lambda root, data, today=None, have=None: [dc.Scan("NAS100", "H1")])
    pl = KnowledgePlanner(tmp_path, tmp_path / "data")
    monkeypatch.setattr(pl, "downloading", lambda: frozenset())
    tasks = pl._discover(NOW)
    assert [t.kind for t in tasks] == ["discover"] and tasks[0].exclusive and tasks[0].fn is dc.task
    monkeypatch.setattr(pl, "downloading", lambda: frozenset({"NAS100"}))
    assert pl._discover(NOW) == []
