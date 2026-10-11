"""scripts/pc_load.py: the PC's load and the owner's presence for the helper (T-100). Windows' own calls are not
reached here; the window math and the privacy-record walk are."""
import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture(scope="module")
def pc_load():
    spec = importlib.util.spec_from_file_location("pc_load", ROOT / "scripts" / "pc_load.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_cpu_over_the_window_and_the_last_sample(pc_load, monkeypatch):
    marks = iter([(0, 0), (10, 100), (20, 200), (120, 300)])
    monkeypatch.setattr(pc_load, "cpu_times", lambda: next(marks))
    for name in ("free_mb", "idle_s", "fullscreen", "media"):
        monkeypatch.setattr(pc_load, name, lambda: None)
    s = pc_load.Sampler()
    s.one()
    s.one()
    rec = s.one()
    assert rec["cpu_now"] == 100.0                     # the last 2 s: 100 busy of 100
    assert rec["cpu"] == 40.0                          # the window: 120 busy of 300


def test_the_window_forgets_old_samples(pc_load, monkeypatch):
    n = iter(range(100))
    monkeypatch.setattr(pc_load, "cpu_times", lambda: (0, next(n) * 100))
    for name in ("free_mb", "idle_s", "fullscreen", "media"):
        monkeypatch.setattr(pc_load, name, lambda: None)
    s = pc_load.Sampler()
    for _ in range(20):
        s.one()
    assert len(s.marks) == pc_load.WINDOW + 1


class FakeKey:
    def __init__(self, values=None, subs=None):
        self.values, self.subs = values or {}, subs or {}

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


class FakeWinreg:
    """EnumKey / OpenKey / QueryValueEx over FakeKey trees."""

    @staticmethod
    def EnumKey(key, i):
        names = list(key.subs)
        if i >= len(names):
            raise OSError("no more")
        return names[i]

    @staticmethod
    def OpenKey(key, name):
        return key.subs[name]

    @staticmethod
    def QueryValueEx(key, name):
        if name not in key.values:
            raise OSError(name)
        return key.values[name], 11


def test_an_app_holding_the_camera_is_in_use(pc_load):
    tree = FakeKey(subs={"app.done": FakeKey({"LastUsedTimeStart": 5, "LastUsedTimeStop": 9}),
                         "NonPackaged": FakeKey(subs={"C:#zoom.exe": FakeKey({"LastUsedTimeStart": 7,
                                                                             "LastUsedTimeStop": 0})})})
    assert pc_load._in_use(FakeWinreg, tree, 1)


def test_apps_that_stopped_are_not_in_use(pc_load):
    tree = FakeKey(subs={"a": FakeKey({"LastUsedTimeStart": 5, "LastUsedTimeStop": 9}),
                         "never": FakeKey({"LastUsedTimeStart": 0, "LastUsedTimeStop": 0}),
                         "NonPackaged": FakeKey(subs={"b": FakeKey({"LastUsedTimeStart": 3, "LastUsedTimeStop": 4})})})
    assert not pc_load._in_use(FakeWinreg, tree, 1)


def test_write_is_whole_json(pc_load, tmp_path):
    out = tmp_path / "helper" / "load.json"
    pc_load.write({"cpu": 1.0, "idle_s": None}, out)
    assert json.loads(out.read_text(encoding="utf-8")) == {"cpu": 1.0, "idle_s": None}
