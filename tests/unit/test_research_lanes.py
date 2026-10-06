"""Research in parallel lanes (research/lanes.py, research/cores.py; owner, 2026-10-06): backtests, formations,
the evolver and knowledge tests run at once on at most `research.cores` cores; idle lanes' cores are spare."""
import time
from datetime import datetime, timezone

import pytest

from tradelab.evolver import pool
from tradelab.research import cores, lanes
from tradelab.research.worker import ResearchWorker, lane_status_path, read_status

UTC = timezone.utc
NAMES = list(lanes.LANES)


def test_each_working_lane_owns_a_core_and_the_spare_ones_are_shared():
    b = cores.CoreBudget(5, NAMES)
    assert b.free() == 5 and b.snapshot() == dict.fromkeys(NAMES, 0)
    b.start("backtests")
    assert b.take("backtests", 3) == 3 and b.free() == 1                # alone: it gets the spare cores
    b.start("formations")
    assert b.take("formations", 3) == 0                                  # its own core only: none spare now
    b.give_back("backtests", 3)
    assert b.take("formations", 3) == 3 and b.free() == 0
    import threading
    stop = threading.Event()
    stop.set()
    assert b.start("evolver", stop, poll_s=0.01) is False                # all 5 in use: it waits (here: stopped)
    assert sum(b.snapshot().values()) == 5                              # never above the limit
    b.stop("formations")                                                 # its batch ended: 4 cores free again
    assert b.free() == 4 and b.start("evolver") and b.start("knowledge")
    assert b.free() == 2 and sum(b.snapshot().values()) == 3
    b.set_total(2)
    assert b.free() == 0                                                 # a lower limit: no spare until steps end


def test_a_lanes_pool_run_takes_only_free_cores_and_gives_them_back(monkeypatch):
    b = cores.CoreBudget(5, NAMES)
    for n in ("formations", "evolver", "knowledge"):
        b.start(n)
    cores.set_lane(b, "backtests")
    b.start("backtests")
    try:
        sizes = []

        def fake_pool(w):
            if w not in sizes:
                sizes.append(w)
            return _Inline()
        monkeypatch.setattr(pool, "_pool", fake_pool)
        out = pool.run([("d", "S", "M5", "2026-01-01", "2026-01-02")] * 6, 4, fn=_fake)
        assert sizes == [2] and len(out) == 6                             # its own core + the 1 spare
        assert b.free() == 1                                              # given back after the batch
        b.start("backtests")
        b.take("formations", 1)                                           # someone took the spare core
        out = pool.run([("d", "S", "M5", "2026-01-01", "2026-01-02")] * 3, 4, fn=_fake)
        assert sizes == [2] and [o[1] for o in out] == ["ok"] * 3        # no spare: run here, one by one
    finally:
        cores.set_lane(None, None)
    assert cores.extra(3) == 3                                           # outside a lane: as asked


def _fake(doc, sym, tf, a, b, cache=None):
    return "ok"


class _Inline:
    def submit(self, fn, *args):
        class F:
            def result(_):
                return fn(*args)
        return F()


def test_a_lane_rotates_only_over_its_own_kinds(tmp_path, monkeypatch):
    (tmp_path / "control").mkdir()
    asked = []
    w = ResearchWorker(tmp_path, tmp_path / "data", backfill=_NoBackfill(), commit=False, topup_on=False,
                       kinds=lanes.LANES["knowledge"], lane="knowledge")
    monkeypatch.setattr(w, "_plan", lambda kind, now: asked.append(kind))
    w.tick(datetime(2026, 10, 6, 12, tzinfo=UTC))
    assert asked == ["jobs", "calibrate", "datacheck"]
    st = lane_status_path(tmp_path / "data", "knowledge")
    assert st.exists() and not (tmp_path / "data" / "research" / "status.json").exists()
    assert "jobs, calibrate, datacheck have no work" in read_status_file(st)["idle_reason"]


class _NoBackfill:
    engine = None
    cache_factory = None


def read_status_file(p):
    import json
    return json.loads(p.read_text(encoding="utf-8"))


def test_the_coordinators_status_shows_every_lane():
    base = {"state": "on", "idle_reason": None, "last_result": None}
    ls = {"backtests": {"current_job": {"id": "c1", "kind": "backfill"}, "last_result": {"at": "2026-10-06T10:00:00", "id": "a"}},
          "formations": {"current_job": None, "last_result": {"at": "2026-10-06T11:00:00", "id": "b"},
                         "idle_reason": "nothing to do"},
          "evolver": {"current_job": {"id": "e1", "kind": "evolver"}, "waiting": {"evolver": "waits"}}}
    out = lanes.merge_status(base, ls, {"backtests": 3, "evolver": 1}, 5)
    assert out["current_job"]["id"] == "c1" and [j["id"] for j in out["jobs_running"]] == ["c1", "e1"]
    assert out["last_result"]["id"] == "b" and out["waiting"] == {"evolver": "waits"}
    assert out["cores"] == {"limit": 5, "in_use": 4} and out["lanes"]["backtests"]["cores"] == 3
    assert out["lanes"]["knowledge"]["current_job"] is None and set(out["lanes"]) == set(lanes.LANES)
    idle = lanes.merge_status(base, {}, {}, 5)
    assert idle["current_job"] is None and idle["idle_reason"] == "nothing to do: every lane is idle"


def test_settings_default_to_five_cores_and_lanes(tmp_path):
    assert lanes.settings(tmp_path) == {"cores": 5, "lanes": True}
    (tmp_path / "control").mkdir()
    (tmp_path / "control" / "bot.yaml").write_text("research: {cores: 3, lanes: false}\n")
    assert lanes.settings(tmp_path) == {"cores": 3, "lanes": False}


def test_the_lane_processes_start_report_and_stop(tmp_path):
    """Real processes: research OFF, so each lane only reports in; then all stop within the grace time."""
    (tmp_path / "control").mkdir()
    (tmp_path / "control" / "research.yaml").write_text('timezone: UTC\ndefault: "off"\nwindows: []\nonce: []\noverride: null\n')
    data = tmp_path / "data"
    ls = lanes.Lanes(tmp_path, data, 5, check_s=0.5)
    try:
        ls.keep_running()
        end = time.monotonic() + 150
        while time.monotonic() < end and not all(lane_status_path(data, n).exists() for n in lanes.LANES):
            time.sleep(0.5)
        assert all(lane_status_path(data, n).exists() for n in lanes.LANES)
        assert all(p.is_alive() for p in ls.procs.values()) and ls.cores() == dict.fromkeys(NAMES, 0)
    finally:
        ls.stop(grace_s=30)
    assert not any(p.is_alive() for p in ls.procs.values())
    assert read_status(data) is None                                     # lanes never write the coordinator's file
