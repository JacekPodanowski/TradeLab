"""The VPS side of the PC helper (research/remote.py, the scheduler's remote cores; docs/CORES.md -> The PC helper):
leases, what a helper may run, the heaviest task first, a lost lease back to the queue, the files check, the link's
token, the time estimates with and without the PC."""
import pickle
import urllib.error
import urllib.request
from datetime import datetime, timezone

import numpy as np
import pytest

from tradelab.research import remote
from tradelab.research.planners import Planner
from tradelab.research.scheduler import Inline, Scheduler, Task

UTC = timezone.utc
NOW = datetime(2026, 10, 11, tzinfo=UTC)
CODE = {"commit": "abc123", "src": "tree1", "deps": "d"}


def echo(x):
    return x


class Lane(Planner):
    """A lane whose queue is [(key, kind, weight)]."""

    def __init__(self, lane, items=()):
        super().__init__(".", ".")
        self.lane, self.items, self.got, self.back = lane, list(items), [], []

    def refresh(self, now):
        self.tasks = [Task(self.lane, k, f"{self.lane} {k}", echo, (k,), kind=kind, weight=w, exclusive=k.startswith("!"))
                      for k, kind, w in self.items if k not in self.inflight]
        self.count(t.weight for t in self.tasks)

    def record(self, task, status, value, secs):
        self.items = [i for i in self.items if i[0] != task.key]
        self.got.append((task.key, status, value))
        return status

    def cancelled(self, task, checkpoint=None):
        super().cancelled(task, None)
        self.back.append((task.key, checkpoint))


class Clock:
    def __init__(self):
        self.t = 1000.0

    def __call__(self):
        return self.t


def setup(local=1, lanes=None, clock=None, tmp=None):
    clock = clock or Clock()
    hub = remote.Hub(tmp or ".", tmp or ".", "tok", code=dict(CODE), clock=clock)
    lanes = lanes or [Lane("backtests"), Lane("formations"), Lane("evolver"), Lane("knowledge")]
    s = Scheduler({p.lane: p for p in lanes}, local, lambda n: Inline(), clock=clock, remote=hub)
    s.set_on(True)
    return s, hub, clock, {p.lane: p for p in lanes}


def hello(hub, free=2, cores=2, boot="b1", src="tree1", **kw):
    return hub.sync({"name": "pc", "boot": boot, "code": {"src": src}, "cores": cores, "free": free, "usual": cores, **kw})


class Held(Inline):
    """Local workers that never finish (so the remote cores' share is easy to see)."""

    def submit(self, i, tid, fn, args):
        self.msgs = []


def test_a_remote_core_takes_the_heaviest_task_it_may_run_and_never_an_exclusive_or_formation():
    bt = Lane("backtests", [("c1y", "backfill", 1.0), ("c10y", "backfill", 10.0), ("!cal", "backfill", 1.0)])
    fm = Lane("formations", [("f1", "formations", 5.0)])
    s, hub, clock, _ = setup(local=1, lanes=[bt, fm, Lane("evolver"), Lane("knowledge")])
    s.make = lambda n: Held()
    s.ex = None
    s.paused, s.on = True, False
    s.set_on(True)
    hello(hub, free=2, cores=2)
    s.step(NOW)
    on = [(sl.remote, sl.task.key if sl.task else None) for sl in s.slots]
    assert on[0] == (False, "c1y")                              # the VPS's own core: its lane's order
    assert (True, "c10y") in on                                 # the PC: the heaviest it may run
    assert all(k not in ("f1", "!cal") for r, k in on if r)     # a formation test or exclusive task stays on the VPS
    out = hello(hub, free=2, cores=2)
    assert [t["title"] for t in out["tasks"]] == ["backtests c10y"] and out["cancel"] is False
    assert hello(hub, free=2, cores=2)["tasks"] == []           # a lease is sent once


def test_a_result_from_the_pc_reaches_the_planner_and_teaches_the_pc_rate():
    bt = Lane("backtests", [("c10y", "backfill", 10.0)])
    s, hub, clock, ln = setup(local=1, lanes=[bt, Lane("formations"), Lane("evolver"), Lane("knowledge")])
    s.make = lambda n: Held()
    s.ex = None
    s.paused, s.on = True, False
    s.set_on(True)
    hello(hub)
    s.step(NOW)                                                 # the local core takes c10y first (its own lane)
    assert s.slots[0].task.key == "c10y"
    bt.items.append(("c5y", "backfill", 5.0))
    s.dirty.add("backtests")
    s.step(NOW)
    lid = hello(hub)["tasks"][0]["lease"]
    hello(hub, running={lid: 0.5})
    s.step(NOW)
    pc = [sl for sl in s.slots if sl.remote and sl.task][0]
    assert pc.progress == 0.5 and s.status()["cores"][pc.n - 1]["pc"] is True
    hello(hub, done=[(lid, pickle.dumps(("ok", "five")), 50.0)])
    s.step(NOW)
    assert ("c5y", "ok", "five") in bt.got
    assert s.rates_pc == {"backtests": 10.0} and s.rates == {}  # 50 s for 5 years, on the PC's own rate
    assert s.last_result["pc"] is True


def test_a_lease_not_renewed_goes_back_to_its_queue_and_its_late_result_is_dropped():
    ev = Lane("evolver", [("u1", "evolver", 3.0), ("u2", "evolver", 1.0)])
    s, hub, clock, _ = setup(local=1, lanes=[Lane("backtests"), Lane("formations"), ev, Lane("knowledge")])
    hello(hub, free=1, cores=1)
    s.make = lambda n: Held()
    s.ex = None
    s.paused, s.on = True, False
    s.set_on(True)
    s.step(NOW)
    lid = hello(hub, free=1, cores=1)["tasks"][0]["lease"]
    clock.t += remote.LEASE_S + 1                               # the PC slept
    s.step(NOW)
    assert ev.back and ev.back[0][0] in ("u1", "u2") and not s.deaths   # back to the queue, not a death
    hello(hub, free=0, cores=1, done=[(lid, pickle.dumps(("ok", "late")), 9.0)])
    s.step(NOW)
    assert not any(v == "late" for _, _, v in ev.got)           # the lease is gone: dropped


def test_a_refused_task_runs_on_the_vps_and_a_restarted_helper_loses_its_leases():
    ev = Lane("evolver", [("u1", "evolver", 3.0)])
    busy = Lane("backtests", [("b1", "local", 1.0)])            # keeps the VPS's one core busy at first
    s, hub, clock, _ = setup(local=1, lanes=[busy, Lane("formations"), ev, Lane("knowledge")])
    s.make = lambda n: Held()
    s.ex = None
    s.paused, s.on = True, False
    s.set_on(True)
    hello(hub, free=1, cores=1)
    s.step(NOW)
    pc = [sl for sl in s.slots if sl.remote][0]
    assert pc.task.key == "u1"
    lid = hello(hub, free=1, cores=1)["tasks"][0]["lease"]
    hello(hub, free=0, cores=1, refused=[(lid, "strategies/x.yaml differs")])
    s.ex.msgs.append(("done", 1, s.slots[0].tid, pickle.dumps(("ok", "b1")), 1.0))   # the VPS's core is free again
    s.step(NOW)
    assert ("evolver", "u1") in s.local_only and s.slots[0].task.key == "u1"   # the VPS's core takes it
    ev.items.append(("u2", "evolver", 2.0))
    s.dirty.add("evolver")
    s.step(NOW)
    lid = hello(hub, free=1, cores=1)["tasks"][0]["lease"]
    hello(hub, free=1, cores=1, boot="b2")                      # the helper restarted: its lease is lost
    s.step(NOW)
    assert s.deaths == {("evolver", "u2"): 1}


def test_sleep_reaches_the_helper_and_its_saved_place_comes_back():
    ev = Lane("evolver", [("u1", "evolver", 3.0)])
    busy = Lane("backtests", [("b1", "local", 1.0)])
    s, hub, clock, _ = setup(local=1, lanes=[busy, Lane("formations"), ev, Lane("knowledge")])
    hello(hub, free=1, cores=1)
    s.make = lambda n: Held()
    s.ex = None
    s.paused, s.on = True, False
    s.set_on(True)
    s.step(NOW)
    lid = hello(hub, free=1, cores=1)["tasks"][0]["lease"]
    s.set_on(False)
    out = hello(hub, free=0, cores=1, running={lid: 0.4})
    assert out["cancel"] is True
    hello(hub, free=0, cores=1, done=[(lid, pickle.dumps(("cancelled", {"month": "2020-01"})), 30.0)])
    s.step(NOW)
    assert ev.back == [("u1", {"month": "2020-01"})]
    assert not any(sl.remote for sl in s.slots)                 # asleep: the PC's cores go


def test_a_helper_on_other_code_gets_no_cores_and_no_tasks():
    s, hub, clock, _ = setup()
    hello(hub, src="other")
    assert hub.capacity() == 0
    s.step(NOW)
    assert not any(sl.remote for sl in s.slots)
    assert hub.status()["code_ok"] is False


def test_the_finish_estimate_with_the_pc_and_on_the_vps_alone():
    bt = Lane("backtests", [(f"c{i}", "backfill", 1.0) for i in range(8)])
    s, hub, clock, _ = setup(local=2, lanes=[bt, Lane("formations"), Lane("evolver"), Lane("knowledge")])
    s.rates, s.rates_pc, hub.known_cores = {"backtests": 60.0}, {"backtests": 30.0}, 2
    s.make = lambda n: Held()
    s.ex = None
    s.paused, s.on = True, False
    s.set_on(True)
    s.step(NOW)
    left = s.left()
    assert left["eta_vps_s"] == 240                             # 8 years x 60 s over 2 VPS cores
    assert left["eta_pc_s"] == 80                               # + 2 PC cores at 30 s: 8 / (2/60 + 2/30)
    assert left["pc_cores"] == 2


def test_the_files_a_task_names_and_the_path_swap(tmp_path):
    root, data = tmp_path, tmp_path / "data"
    (root / "strategies").mkdir()
    (data / "bars").mkdir(parents=True)
    f = root / "strategies" / "a.yaml"
    f.write_bytes(b"x: 1\r\n")
    (data / "bars" / "m.csv").write_text("t")
    args = (None, str(root), str(data), (str(f), "EURUSD", "M15", "2020-01-01", str(data / "bars" / "m.csv")))
    got = remote.files_of(args, root, data)
    assert got == {"strategies/a.yaml": remote.file_hash(f)}    # data/ and directories never count
    f2 = tmp_path / "b.yaml"
    f2.write_bytes(b"x: 1\n")
    assert remote.file_hash(f2) == got["strategies/a.yaml"]      # CRLF and LF are the same content
    swapped = remote.remap(args, [(str(data), "/pc/data"), (str(root), "/pc")])
    assert swapped[1] == "/pc" and swapped[2] == "/pc/data" and swapped[3][0].replace("\\", "/") == "/pc/strategies/a.yaml"


def test_only_backtest_units_may_leave_the_vps():
    assert remote.leasable(Task("backtests", "k", "t", echo, kind="backfill"))
    assert remote.leasable(Task("knowledge", "k", "t", echo, kind="jobs"))
    assert not remote.leasable(Task("formations", "k", "t", echo, kind="formations"))
    assert not remote.leasable(Task("knowledge", "k", "t", echo, kind="datacheck", exclusive=True))
    assert remote.enabled({"LAB_MODE": "vps", "LAB_TOKEN": "x"}) and not remote.enabled({"LAB_MODE": "vps"})
    assert not remote.enabled({"LAB_MODE": "local", "LAB_TOKEN": "x"})


def test_the_link_checks_the_token_before_reading_anything():
    hub = remote.Hub(".", ".", "secret", code=dict(CODE))
    srv = remote.serve(hub, "127.0.0.1", 0)
    try:
        url = f"http://127.0.0.1:{srv.server_address[1]}"
        req = {"name": "pc", "boot": "b", "code": {"src": "tree1"}, "cores": 1, "free": 0}
        assert remote.Link(url, "secret").call("/helper/sync", req)["code"] == CODE
        with pytest.raises(remote.LinkError, match="401"):
            remote.Link(url, "wrong").call("/helper/sync", req)
        with pytest.raises(urllib.error.HTTPError, match="401"):  # no token: refused before the body is unpickled
            urllib.request.urlopen(urllib.request.Request(url + "/helper/sync", data=b"junk", method="POST"))
    finally:
        srv.shutdown()
    with pytest.raises(RuntimeError):
        remote.serve(remote.Hub(".", ".", "", code=dict(CODE)), "127.0.0.1", 0)


class FakeCache:
    def __init__(self, covered):
        self.covered = covered

    def ensure(self, *a):
        raise LookupError("no broker here")

    def missing(self, symbol, tf, a, b):
        return [] if self.covered else [(a, b)]

    def load_rows(self, symbol, tf, a, b):
        return np.array([[a.timestamp(), 1, 2, 0.5, 1.5, 10]])


def test_bars_come_from_the_vps_cache_and_a_gap_is_refused():
    hub = remote.Hub(".", ".", "tok", code=dict(CODE))
    hub._cache = FakeCache(True)
    out = hub.bars({"symbol": "EURUSD", "start": "2020-01-01T00:00:00+00:00", "end": "2020-01-02T00:00:00+00:00"})
    assert out["rows"].shape == (1, 6)
    hub._cache = FakeCache(False)
    assert "not in the VPS's bar cache" in hub.bars({"symbol": "EURUSD", "start": "2020-01-01T00:00:00+00:00",
                                                     "end": "2020-01-02T00:00:00+00:00"})["error"]

    class L:
        def call(self, path, req):
            return {"rows": np.array([[1577836800, 1, 2, 0.5, 1.5, 10]])} if req["symbol"] == "EURUSD" else {"error": "gap"}
    src = remote.RemoteBarSource(L(), "icmarkets")
    bars = src.fetch("EURUSD", "M1", datetime(2020, 1, 1, tzinfo=UTC), datetime(2020, 1, 2, tzinfo=UTC))
    assert bars[0].time == datetime(2020, 1, 1, tzinfo=UTC) and bars[0].close == 1.5
    with pytest.raises(LookupError):                            # a gap waits like a broker gap (backtest/run.ensure)
        src.fetch("GBPUSD", "M1", datetime(2020, 1, 1, tzinfo=UTC), datetime(2020, 1, 2, tzinfo=UTC))
