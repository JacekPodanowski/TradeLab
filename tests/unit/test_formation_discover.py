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


# ---------------- part 2: the shape detector and the filed formations ----------------
def test_shape_indicator_gives_the_scans_numbers(bars):
    from tradelab.strategy import indicators as I
    c = [1.5, 1.2, 1.0, 0.8, 0.9, 0.7, 0.5, 0.4, 0.2, 0.1, 0.05, 0.0]
    x = dc.paths(bars.close, dc.atr(bars.high, bars.low, bars.close), len(c))
    want = np.sqrt(((x - np.array(c[:-1])) ** 2).sum(axis=1))
    np.testing.assert_array_equal(I.shape(bars, c)["value"], want)
    late = I.shape(bars.slice(2000), c)["value"]                       # no bar after t goes into t's value
    np.testing.assert_array_equal(late, want[:2000])


def test_words_say_the_shape_or_nothing():
    assert dc.words([0.3, 0.1, -0.2, 0.2, 0.0])[1] == "flat"
    assert dc.words([-3.0, -2.2, -1.5, -0.7, 0.0]) == ("a steady rise of 3.0 ATR over 5 bars", "up")
    assert dc.words([0.0, 2.0, 3.0, 1.5, 0.0])[1] == "down"           # a rise, then a drop
    assert dc.words([3.0, 0.0, -2.0, -1.0, 0.0])[1] == "up"           # a fall, then a rebound
    assert dc.words([0.0, 3.0, -3.0, 3.0, 0.0]) is None                # a zigzag: no plain shape


@pytest.fixture
def filed(tmp_path: Path, bars, monkeypatch):
    monkeypatch.setattr(dc, "FILE_MIN", 5)                             # the walk's clusters are small
    (tmp_path / "control").mkdir()
    (tmp_path / "control" / "symbols.yaml").write_text("active: [NAS100]\n")
    rec = dc.run(tmp_path, tmp_path / "data", dc.Scan("NAS100", "H1"), NOW, bars=bars)
    return tmp_path, rec


def test_candidates_filed_as_formations_the_draft_check_passes(filed):
    from tradelab.research.draftcheck import check
    from tradelab.formations.spec import files, load
    root, rec = filed
    assert rec["filed"] and set(rec["filed"]) <= {c["id"] for c in rec["candidates"]}
    got = [p for p in files(root) if p.parent.name == "discovered"]
    assert sorted(p.stem for p in got) == sorted(rec["filed"])
    for p in got:
        f = load(p)
        assert f["status"] == "untested" and f["source"]["type"] == "discovered" and f["id"] == p.stem
        assert check(p, root) == ([], [])
        assert (root / "results" / "charts" / f"{p.stem}_shape.svg").exists()
    assert len(Ledger(root / "data").pool("formations")) == len(rec["candidates"])   # filing counts nothing


def test_a_filed_formation_is_never_rewritten_or_refiled(filed):
    root, rec = filed
    p = root / "formations" / "discovered" / f"{rec['filed'][0]}.yaml"
    p.write_text(p.read_text().replace("status: untested", "status: rejected"))
    arch = root / "formations" / "archive" / f"{rec['filed'][1]}.yaml"
    arch.parent.mkdir(parents=True)
    (root / "formations" / "discovered" / arch.name).replace(arch)
    again = dc.file_candidates(root, rec)
    assert "status: rejected" in p.read_text() and rec["filed"][1] not in again
    assert not (root / "formations" / "discovered" / arch.name).exists()


def test_a_tested_candidate_counts_once(tmp_path: Path, bars):
    s = dc.Scan("NAS100", "H1")
    rec = dc.run(tmp_path, tmp_path / "data", s, NOW, bars=bars)
    led = Ledger(tmp_path / "data")
    cid = rec["candidates"][0]["id"]
    led.trial("formations", cid, 0.01, n=120)                          # the Formationer's test of its file
    rows = led.pool("formations")
    assert len(rows) == len(rec["candidates"]) and [r["p"] for r in rows if r["subject"] == cid] == [0.01]
    assert len(led.pool_all("formations")) == len(rec["candidates"]) + 1
    assert dc.run(tmp_path, tmp_path / "data", s, NOW, bars=bars)["counted_now"] == 0   # never counted again


def test_a_scan_from_before_filing_runs_once_more(tmp_path: Path):
    (tmp_path / "control").mkdir()
    (tmp_path / "control" / "discover.yaml").write_text("scans:\n  - {symbol: NAS100, tf: H1}\n")
    s = dc.Scan("NAS100", "H1")
    dc._write_json(dc.out_json(tmp_path / "data", s), {"scan": s.id, "at": NOW.isoformat(), "candidates": []})
    assert [x.id for x in dc.due(tmp_path, tmp_path / "data", NOW.date(), lambda sym: True)] == [s.id]


def test_archive_and_restore_a_discovered_formation(filed):
    from tradelab import archive
    root, rec = filed
    fid = rec["filed"][0]
    moved = archive.formation(root, fid, "rejected", NOW.date())
    assert f"formations/discovered/{fid}.yaml" in moved and f"results/charts/{fid}_shape.svg" in moved
    assert (root / "formations" / "archive" / f"{fid}.yaml").exists()
    archive.restore(root, "formation", fid)
    assert (root / "formations" / "discovered" / f"{fid}.yaml").exists()
    assert (root / "results" / "charts" / f"{fid}_shape.svg").exists()


# ---------------- part 4: every symbol, paced, each scan counted ----------------
def _control(root: Path, text: str) -> None:
    (root / "control").mkdir(exist_ok=True)
    (root / "control" / "discover.yaml").write_text(text)


def test_a_line_for_many_symbols_and_timeframes(tmp_path: Path):
    _control(tmp_path, "scans:\n  - {symbol: NAS100, tf: H1}\n  - {symbols: [NAS100, XAUUSD], tfs: [H1, H4], move_atr: 2.0}\n")
    assert [(s.symbol, s.tf) for s in dc.scans(tmp_path)] == [("NAS100", "H1"), ("NAS100", "H4"), ("XAUUSD", "H1"),
                                                              ("XAUUSD", "H4")]          # listed twice: one scan


def test_new_scans_run_one_at_a_time_after_the_verdicts(tmp_path: Path):
    _control(tmp_path, "scans:\n  - {symbols: [NAS100, XAUUSD, EURUSD], tfs: [H1]}\n")
    have = lambda sym: sym != "NAS100"                 # noqa: E731  NAS100's history isn't there: the next one goes
    data = tmp_path / "data"
    assert [s.symbol for s in dc.due(tmp_path, data, NOW.date(), have)] == ["XAUUSD"]
    disc = tmp_path / "formations" / "discovered"
    disc.mkdir(parents=True)
    (disc / "disc_a.yaml").write_text("id: disc_a\nstatus: untested\n")
    assert dc.waiting(tmp_path) == ["disc_a"] and dc.due(tmp_path, data, NOW.date(), have) == []
    (disc / "disc_a.yaml").write_text("id: disc_a\nstatus: needs_more_data\n")
    assert [s.symbol for s in dc.due(tmp_path, data, NOW.date(), have)] == ["XAUUSD"]
    _control(tmp_path, "pace: none\nscans:\n  - {symbols: [NAS100, XAUUSD, EURUSD], tfs: [H1]}\n")
    (disc / "disc_a.yaml").write_text("id: disc_a\nstatus: testing\n")
    assert [s.symbol for s in dc.due(tmp_path, data, NOW.date(), have)] == ["XAUUSD", "EURUSD"]


def test_a_failed_scan_is_paced_a_refile_is_not(tmp_path: Path):
    _control(tmp_path, "scans:\n  - {symbols: [NAS100, XAUUSD], tfs: [H1]}\n")
    data = tmp_path / "data"
    a, b = dc.Scan("NAS100", "H1"), dc.Scan("XAUUSD", "H1")
    dc._write_json(dc.out_json(data, a), {"scan": a.id, "at": NOW.isoformat(), "candidates": []})   # from before filing
    dc._write_json(dc.out_json(data, b), {"scan": b.id, "at": "2026-10-11T00:00:00", "error": "x"})
    disc = tmp_path / "formations" / "discovered"
    disc.mkdir(parents=True)
    (disc / "disc_a.yaml").write_text("status: untested\n")
    assert [s.id for s in dc.due(tmp_path, data, NOW.date(), lambda sym: True)] == [a.id]


def test_index_counts_every_scan_and_reads_the_verdicts(filed):
    root, rec = filed
    data = root / "data"
    s = dc.Scan("NAS100", "H1")
    _control(root, "scans:\n  - {symbols: [NAS100, XAUUSD], tfs: [H1]}\n")
    first, second = rec["filed"][0], rec["filed"][1]
    p = root / "formations" / "discovered" / f"{first}.yaml"
    p.write_text(p.read_text().replace("status: untested", "status: rejected"))
    arch = root / "formations" / "archive" / f"{second}.yaml"
    arch.parent.mkdir(parents=True)
    (root / "formations" / "discovered" / arch.name).replace(arch)
    arch.write_text(arch.read_text().replace("status: untested", "status: confirmed"))
    ix = dc.index(root, data)
    row = ix["scans"][0]
    assert row["scan"] == s.id and row["counted"] == len(rec["candidates"]) == ix["trials"] == ix["pool"]
    assert row["verdicts"] == {"rejected": 1, "confirmed": 1, "untested": len(rec["filed"]) - 2}
    assert ix["scans"][1]["at"] is None and ix["next"] == dc.Scan("XAUUSD", "H1").id
    assert ix["waiting"] and ix["paced"]
    _control(root, "scans:\n  - {symbol: XAUUSD, tf: H1}\n")       # taken out of the list: still counted
    text = dc.write_index(root, data, NOW).read_text(encoding="utf-8")
    assert f"{s.id}](" in text and "no longer listed" in text and f"{len(rec['candidates'])} discovery candidates" in text
    assert f"[{second}](../{second}.md)" in text and "waiting for the verdicts" in text


def test_a_scan_run_writes_the_index(tmp_path: Path, bars):
    dc.run(tmp_path, tmp_path / "data", dc.Scan("NAS100", "H1"), NOW, bars=bars)
    assert dc.index_path(tmp_path).exists()


def test_a_verdict_on_a_discovered_formation_rewrites_the_index(filed, monkeypatch):
    from tradelab.formations import run as frun
    root, rec = filed
    dc.index_path(root).unlink()
    frun._discover_index(root, root / "data", {"source": {"type": "paper"}})
    assert not dc.index_path(root).exists()
    frun._discover_index(root, root / "data", {"source": {"type": "discovered"}})
    assert dc.index_path(root).exists()
