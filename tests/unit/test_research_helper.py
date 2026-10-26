"""The PC helper (research/helper.py; docs/CORES.md -> The PC helper): the load from other programs, the back-off,
Full power, and a task leased by the VPS's scheduler, run on the PC and recorded on the VPS."""
import pickle
from datetime import datetime, timedelta, timezone

from tradelab.research import helper as H
from tradelab.research import remote
from tradelab.research.scheduler import Inline, Scheduler, Task

from .test_research_remote import CODE, Clock, Held, Lane

UTC = timezone.utc
NOW = datetime(2026, 10, 11, 12, tzinfo=UTC)


def add(a, b):
    return a + b


def s(t, own_us=0, own_mb=0, host=None, proc=None, avail_mb=None, cores=8):
    return {"t": t, "own_us": own_us, "own_mb": own_mb, "host": host, "proc": proc, "avail_mb": avail_mb, "cores": cores}


# the owner at the PC with scripts/pc_load.py running (a fresh load.json): the `light` level, not the blind `full`
AT_THE_PC = {"cpu": 0, "free_mb": 9000, "cores": 8, "idle_s": 5.0}


def test_the_load_of_other_programs_is_the_pc_minus_the_helper():
    ld = H.Load()
    ld.measure(s(0, own_us=0, host={"cpu": 50, "free_mb": 8000, "cores": 8}))
    m = ld.measure(s(30, own_us=30 * 2 * 1_000_000, own_mb=2000, host={"cpu": 50, "free_mb": 3000, "cores": 8}))
    assert m["own_cpu"] == 25.0 and m["others_cpu"] == 25.0      # 2 of 8 cores are ours: others 25%
    assert m["free_mb"] == 5000 and not m["over"]                # 3 GB free + our 2 GB: 5 GB without us
    m = ld.measure(s(60, own_us=60 * 2 * 1_000_000, host={"cpu": 70, "free_mb": 3000, "cores": 8}))
    assert m["over"] and "45% of the CPU" in m["why"] and "2.9 GB RAM" in m["why"]
    ld = H.Load()                                                # no pc_load.py: /proc's numbers
    ld.measure(s(0, proc=(100, 1000), avail_mb=9000))
    m = ld.measure(s(30, proc=(500, 2000), avail_mb=9000))
    assert m["source"] == "proc" and m["others_cpu"] == 40.0 and m["over"]


def test_the_levels_light_away_and_back_at_once_when_the_owner_returns():
    g = H.Governor(usual=2, most=8)
    g.update(0, {"idle_s": 5.0})
    assert g.want(0, False) == (2, True, "light")                 # the owner at the PC: a few cores
    g.update(2, {"idle_s": H.AWAY_S})
    assert g.want(2, False) == (8, True, "away")                  # away 10 min: all cores
    g.update(4, {"idle_s": 0.5})
    assert g.want(4, False) == (2, True, "light")                 # a key pressed: light on the next read
    g = H.Governor(usual=2, most=8)
    g.update(0, {"idle_s": None})                                 # no pc_load.py: the owner can't be seen
    assert g.want(0, False)[2] == "light"


def test_the_back_off_holds_after_the_last_busy_sample_and_full_power_ignores_it():
    g = H.Governor(usual=2, most=8)
    g.update(10, {"over": True, "hard": False, "idle_s": 1.0})
    assert g.want(12, False) == (0, False, "backoff")             # other programs busy: no worker, no new task
    g.update(14, {"over": True, "hard": True, "idle_s": 1.0})
    assert g.want(16, False) == (0, False, "backoff")             # full screen, a call or low RAM: none
    g.update(20, {"over": False, "idle_s": 900.0})
    assert g.want(14 + H.QUIET_S - 1, False) == (0, False, "backoff")
    assert g.want(14 + H.QUIET_S, False) == (8, True, "away")
    assert g.want(16, True) == (8, True, "full")                  # Full power: all cores, the back-off ignored


def test_without_pc_load_the_helper_stops_and_says_how_to_start_it(tmp_path, caplog):
    h = H.Helper(tmp_path, tmp_path / "data", Down(), executor=Inline(), usual=2, most=4, code=dict(CODE),
                 sampler=lambda: s(0), name="pc")
    assert h.step() is False                                      # no pc_load.py data: nothing is taken, it stops
    assert "helper_up.ps1" in caplog.text


def test_the_owner_s_presence_from_pc_load_and_hard_reasons():
    host = {"cpu": 5, "free_mb": 9000, "cores": 8, "idle_s": 700, "fullscreen": True, "media": False}
    m = H.Load().measure(s(0, host=host))
    assert m["over"] and m["hard"] and "full-screen" in m["why"] and m["idle_s"] == 700.0
    m = H.Load().measure(s(0, host={**host, "fullscreen": False, "media": True}))
    assert m["hard"] and "camera or microphone" in m["why"]
    m = H.Load().measure(s(0, host={**host, "fullscreen": None, "media": None}))   # unreadable: not in use
    assert not m["over"] and not m["hard"]


def test_the_helper_s_own_cpu_is_taken_over_the_same_10_s_window_as_pc_load_s():
    ld = H.Load()
    for t in range(0, 22, 2):                                     # a sync every 2 s, 2 of 8 cores ours
        m = ld.measure(s(t, own_us=t * 2 * 1_000_000, host={"cpu": 40, "free_mb": 9000, "cores": 8}))
    assert ld.hist[0]["t"] == 10 and m["own_cpu"] == 25.0 and m["others_cpu"] == 15.0


def test_full_power_lasts_1_to_12_hours_and_ends_by_itself(tmp_path):
    assert H.full_until(tmp_path, NOW) is None
    assert H.set_full(tmp_path, 3, NOW)["until"] == (NOW + timedelta(hours=3)).isoformat(timespec="seconds")
    assert H.full_until(tmp_path, NOW + timedelta(hours=2)) is not None
    assert H.full_until(tmp_path, NOW + timedelta(hours=3, minutes=1)) is None
    H.set_full(tmp_path, 30, NOW)
    assert H.full_until(tmp_path, NOW + timedelta(hours=12, minutes=1)) is None   # clamped to 12 h
    H.set_full(tmp_path, None, NOW)
    assert H.full_until(tmp_path, NOW) is None


class HubLink:
    """The helper's link straight into a hub, through pickle both ways (what travels must pickle)."""

    def __init__(self, hub):
        self.hub, self.url, self.calls = hub, "test", []

    def call(self, path, req):
        self.calls.append(req)
        return pickle.loads(pickle.dumps(self.hub.sync(pickle.loads(pickle.dumps(req)))))


class Down:
    url = "down"

    def call(self, path, req):
        raise remote.LinkError("the VPS can't be reached")


def vps(tmp_path, items, local=1):
    clock = Clock()
    hub = remote.Hub(tmp_path, tmp_path / "data", "tok", code=dict(CODE), clock=clock)
    busy = Lane("backtests", [("b1", "local", 1.0)])               # the VPS's own core stays busy
    ev = Lane("evolver", items)
    s_ = Scheduler({p.lane: p for p in (busy, Lane("formations"), ev, Lane("knowledge"))}, local, lambda n: Held(),
                   clock=clock, remote=hub)
    s_.set_on(True)
    return s_, hub, ev


def pc(tmp_path, hub, **kw):
    return H.Helper(tmp_path, tmp_path / "data", HubLink(hub), executor=Inline(), usual=2, most=4, code=dict(CODE),
                    sampler=lambda: s(0, host=AT_THE_PC), name="pc", **kw)


def test_a_task_leased_by_the_vps_runs_on_the_pc_and_its_result_is_recorded_there(tmp_path):
    s_, hub, ev = vps(tmp_path, [("u1", "evolver", 2.0)])
    ev.refresh = lambda now, ev=ev: setattr(ev, "tasks", [Task("evolver", "u1", "evolver u1", add, (40, 2), kind="evolver",
                                                              weight=2.0)] if "u1" not in ev.inflight and ev.items else [])
    h = pc(tmp_path, hub)
    assert h.step()                                              # hello: 2 cores offered
    s_.step(NOW)                                                 # the VPS gives one to u1
    assert [sl.task.key for sl in s_.slots if sl.remote and sl.task] == ["u1"]
    h.step()                                                     # takes it and runs it (inline)
    h.step()                                                     # sends the result
    s_.step(NOW)
    assert ev.got == [("u1", "ok", 42)]
    st = H.read_state(tmp_path / "data")
    assert st["mode"] == "light" and st["cores"] == 2 and st["link"]["ok"]


def test_the_pc_refuses_a_task_whose_file_differs_and_takes_nothing_while_backing_off(tmp_path):
    (tmp_path / "strategies").mkdir()
    f = tmp_path / "strategies" / "a.yaml"
    f.write_text("x: 1\n")
    s_, hub, ev = vps(tmp_path, [("u1", "evolver", 2.0)])
    ev.refresh = lambda now, ev=ev: setattr(ev, "tasks", [Task("evolver", "u1", "evolver u1", add, (str(f), ""),
                                                              kind="evolver")] if "u1" not in ev.inflight and ev.items else [])
    h = pc(tmp_path, hub)
    h.step()
    s_.step(NOW)                                                 # leased with the VPS's hash of a.yaml
    f.write_text("x: 2\n")                                       # the PC's copy differs
    h.step()
    h.step()
    s_.step(NOW)
    assert ("evolver", "u1") in s_.local_only and not ev.got     # back to the VPS, never run on the other copy
    h.gov.update(h.clock(), {"over": True})                      # other programs need the PC
    h.step()
    assert h.mode == "backoff" and h.link.calls[-1]["free"] == 0


def test_the_pc_keeps_its_results_while_the_link_is_down(tmp_path):
    h = H.Helper(tmp_path, tmp_path / "data", Down(), executor=Inline(), usual=2, most=4, code=dict(CODE),
                 sampler=lambda: s(0, host=AT_THE_PC))
    h.done.append(("1-1", b"x", 1.0))
    assert h.step()
    assert h.done == [("1-1", b"x", 1.0)]                        # sent at the next sync that works
    assert "can't be reached" in H.read_state(tmp_path / "data")["link"]["error"]


class FakeTree:
    def __init__(self, root, src):
        self.root, self.src, self.asked = root, src, []

    def checkout(self, commit):
        self.asked.append(commit)
        return True


def test_new_code_on_the_vps_the_pc_takes_nothing_then_checks_it_out_and_restarts(tmp_path, monkeypatch):
    hub = remote.Hub(tmp_path, tmp_path / "data", "tok", code={"commit": "new1", "src": "tree2"}, clock=Clock())
    tree = FakeTree(tmp_path, "tree2")
    monkeypatch.setattr("tradelab.codeversion.fingerprint", lambda root: {"commit": "new1", "src": "tree2"})
    h = H.Helper(tmp_path, tmp_path / "data", HubLink(hub), executor=Inline(), usual=2, most=4, code=dict(CODE),
                 sampler=lambda: s(0, host=AT_THE_PC), tree=tree)
    hub.submit(5, 1, add, (1, 2))
    hub.leases["5-1"]["sent"] = True
    h.slots[1] = {"lease": "5-1", "tid": 9, "progress": None, "title": "t", "since": ""}   # still running a task
    assert h.step() and h.updating and not tree.asked             # finishes its tasks first
    assert hub.capacity() == 0                                    # the VPS offers it nothing meanwhile
    h.slots.clear()
    assert h.step() is False and tree.asked == ["new1"] and h.exit_code == H.EXIT_NEW_CODE


def test_sleep_runs_until_its_time_or_until_ended_and_excludes_full_power(tmp_path):
    assert H.sleep_state(tmp_path, NOW) is None
    rec = H.set_sleep(tmp_path, 2, now=NOW)
    assert rec["until"] == (NOW + timedelta(hours=2)).isoformat(timespec="seconds") and rec["why"] == "sleep"
    assert H.sleep_state(tmp_path, NOW + timedelta(hours=1)) and not H.sleep_state(tmp_path, NOW + timedelta(hours=2))
    H.set_sleep(tmp_path, None, why="meditate", now=NOW)                    # no end: until it is ended
    assert H.sleep_state(tmp_path, NOW + timedelta(days=30))["why"] == "meditate"
    H.set_full(tmp_path, 3, NOW)                                             # the newer wins
    assert H.sleep_state(tmp_path, NOW) is None and H.full_until(tmp_path, NOW)
    H.set_sleep(tmp_path, 1, now=NOW)
    assert H.full_until(tmp_path, NOW) is None and H.sleep_state(tmp_path, NOW)
    H.set_sleep(tmp_path, on=False)
    assert H.sleep_state(tmp_path, NOW) is None
    assert H.Governor(4, 8).want(0, True, asleep=True) == (0, False, "sleep")
    assert set(H.MODE_TEXT) == set(H.MODES)


def test_the_pc_sleeps_alone_its_task_goes_back_to_the_vps_without_a_death(tmp_path):
    s_, hub, ev = vps(tmp_path, [("u1", "evolver", 2.0)])
    clock = Clock()
    h = H.Helper(tmp_path, tmp_path / "data", HubLink(hub), executor=Held(), usual=2, most=4, code=dict(CODE),
                 sampler=lambda: s(0, host=AT_THE_PC), name="pc", clock=clock)
    h.step()
    s_.step(NOW)
    h.step()                                                                 # takes u1; it keeps running (Held)
    assert len(h.slots) == 1
    H.set_sleep(tmp_path / "data", 1)
    h.step()
    assert h.mode == "sleep" and h.ex.stop.is_set()                          # the task is asked to save its place
    assert h.link.calls[-1]["cores"] == 0 and h.link.calls[-1]["free"] == 0
    assert hub.capacity() == 0
    clock.t += H.SLEEP_GRACE_S
    h.step()                                                                 # it didn't stop: given back unfinished
    assert not h.slots and h.link.calls[-1]["returned"] and not h.returned
    s_.step(NOW)
    assert ev.back and ev.back[0][0] == "u1" and not s_.deaths              # requeued on the VPS, not a death
    assert not any(sl.task for sl in s_.slots if sl.remote)
    assert [sl.task.key for sl in s_.slots if not sl.remote and sl.task] == ["b1"]   # the VPS's core keeps working
    st = H.read_state(tmp_path / "data")
    assert st["mode"] == "sleep" and st["running"] == [] and st["sleep"]
    H.set_sleep(tmp_path / "data", on=False)
    h.step()
    assert h.mode == "light" and not h.ex.stop.is_set() and h.link.calls[-1]["free"] == 2


class Shedding(Held):
    """Workers that run until stopped one by one; a stopped task saves its place (`cancelled`, a checkpoint) unless
    `stuck`."""

    def __init__(self, stuck=False):
        super().__init__()
        self.tids, self.held, self.stuck, self.killed = {}, set(), stuck, []

    def submit(self, i, tid, fn, args):
        self.tids[i] = tid

    def cancel_one(self, i):
        self.held.add(i)
        if not self.stuck:
            self.msgs.append(("done", i, self.tids[i], pickle.dumps(("cancelled", {"month": 3})), 1.0))

    def resume_one(self, i):
        self.held.discard(i)

    def kill(self, i):
        self.killed.append(i)


def two_on_the_pc(tmp_path, ex):
    s_, hub, ev = vps(tmp_path, [("u1", "evolver", 2.0), ("u2", "evolver", 2.0)])
    clock = Clock()
    host = {"cpu": 0, "free_mb": 9000, "cores": 4, "idle_s": 900.0}
    h = H.Helper(tmp_path, tmp_path / "data", HubLink(hub), executor=ex, usual=1, most=4, code=dict(CODE),
                 sampler=lambda: s(clock.t, host=host), name="pc", clock=clock)
    h.step()                                                      # away: 3 cores offered
    s_.step(NOW)
    h.step()                                                      # takes u1 and u2
    assert h.mode == "away" and len(h.slots) == 2
    return s_, ev, h, host, clock


def test_the_owner_returns_the_extra_task_saves_its_place_and_resumes_on_the_vps(tmp_path):
    s_, ev, h, host, clock = two_on_the_pc(tmp_path, Shedding())
    host["idle_s"] = 1.0
    clock.t += H.LOAD_EVERY_S
    h.step()                                                      # light: 1 core; one task is stopped at once
    assert h.mode == "light" and len(h.ex.held) == 1
    clock.t += H.LOAD_EVERY_S
    h.step()                                                      # its saved place goes back
    assert len(h.slots) == 1 and h.link.calls[-1]["done"]
    s_.step(NOW)
    assert [b[1] for b in ev.back] == [{"month": 3}] and not s_.deaths     # resumes from its place, not a death
    assert not any(sl.stopped for sl in s_.slots)                 # not shown as stopped: research runs on


def test_a_task_that_doesn_t_stop_is_given_back_and_one_cores_up_again_carries_on(tmp_path):
    s_, ev, h, host, clock = two_on_the_pc(tmp_path, Shedding(stuck=True))
    host["idle_s"] = 1.0
    clock.t += H.LOAD_EVERY_S
    h.step()
    (n,) = h.ex.held
    host["idle_s"] = 900.0                                        # away again before it stopped
    clock.t += H.LOAD_EVERY_S
    h.step()
    assert not h.ex.held and len(h.slots) == 2
    host.update(idle_s=1.0, fullscreen=True)                      # a game: no worker at all
    clock.t += H.LOAD_EVERY_S
    h.step()
    assert h.mode == "backoff" and h.cores == 0 and len(h.ex.held) == 2
    clock.t += H.SAVE_GRACE_S
    h.step()
    assert not h.slots and sorted(h.ex.killed) == [1, 2] and len(h.link.calls[-1]["returned"]) == 2
    s_.step(NOW)
    assert sorted(b[0] for b in ev.back) == ["u1", "u2"] and not s_.deaths


def test_the_vps_owns_sleep_and_full_power_and_the_helper_mirrors_them(tmp_path):
    """The panel runs on the VPS: it writes data/helper/ there; the helper copies it from every sync answer."""
    vps_data, pc_data = tmp_path / "vps" / "data", tmp_path / "pc" / "data"
    hub = remote.Hub(tmp_path / "vps", vps_data, "tok", code=dict(CODE))
    h = H.Helper(tmp_path / "pc", pc_data, HubLink(hub), executor=Inline(), usual=2, most=4, code=dict(CODE),
                 sampler=lambda: s(0, host=AT_THE_PC), name="pc")
    assert h.step() and H.sleep_state(pc_data) is None
    H.set_sleep(vps_data, 2)                                        # the panel's Sleep, on the VPS
    assert h.step() and H.sleep_state(pc_data) and h.step() and h.mode == "sleep"
    H.set_full(vps_data, 3)                                         # the newer wins, as on the VPS
    assert h.step() and H.sleep_state(pc_data) is None and H.full_until(pc_data) is not None
    h.link = Down()                                                 # the link falls: the last controls hold
    assert h.step() and H.full_until(pc_data) is not None
    H.set_full(vps_data, None)
    h.link = HubLink(hub)
    assert h.step() and H.full_until(pc_data) is None


def test_the_hub_sets_sleep_and_full_power_for_the_pc_s_cli_and_reports_the_helper_s_cores(tmp_path):
    hub = remote.Hub(tmp_path, tmp_path / "data", "tok", code=dict(CODE))
    out = hub.control({"sleep": {"hours": 2, "on": True, "why": "sleep"}})["ctl"]
    assert out["sleep"]["until"] and out["full"] is None
    out = hub.control({"full": {"hours": 3}})["ctl"]
    assert out["full"]["until"] and out["sleep"] is None            # exclusive, like the local calls
    assert hub.control({"full": {"hours": None}})["ctl"] == {"sleep": None, "full": None}
    hub.sync({"name": "pc", "boot": "b", "code": dict(CODE), "cores": 4, "free": 0, "usual": 2, "most": 8, "mode": "light"})
    assert hub.status()["most"] == 8
