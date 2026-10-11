"""`tradelab vps pull`: the VPS Lab pulls main at once when asked through the lab-api (gitsync.ask_pull, lab-sync's
GitLink.tick and lab_sync_wait, the `pull_now` call)."""
import threading
from datetime import datetime, timezone

import pytest

from tradelab import gitsync
from tradelab.dashboard import lab_pages

UTC = timezone.utc
NOW = datetime(2026, 10, 11, 15, tzinfo=UTC)


@pytest.fixture
def link(tmp_path, monkeypatch):
    calls = []
    cfg = {**gitsync.DEFAULTS, "pull": True, "publish": False, "publish_paths": ["results"]}
    monkeypatch.setattr(gitsync, "config", lambda root: dict(cfg))

    def fake_pull(root, s, paths=None):
        calls.append("pull")
        return {"from": "aaa", "to": "bbb", "changed": True, "code": True}
    monkeypatch.setattr(gitsync, "pull", fake_pull)
    gl = gitsync.GitLink(tmp_path, env={"LAB_MODE": "vps"}, data=tmp_path / "data")
    return gl, calls, cfg


def test_an_ask_pulls_at_once_and_is_answered(link, tmp_path):
    gl, calls, _ = link
    gl.tick(NOW)                                                   # the usual pull: next one in 5 minutes
    gl.tick(NOW)
    assert calls == ["pull"]
    ask = gitsync.ask_pull(tmp_path / "data")
    gl.tick(NOW)                                                   # asked: pulls now
    assert calls == ["pull", "pull"]
    a = gitsync.pull_answer(tmp_path / "data")
    assert a["id"] == ask["id"] and a["result"]["to"] == "bbb" and a["result"]["code"]
    assert gitsync.pull_asked(tmp_path / "data") is None           # the ask is used up


def test_an_ask_while_pulling_is_off_says_so(link, tmp_path):
    gl, calls, cfg = link
    cfg["pull"] = False
    gitsync.ask_pull(tmp_path / "data")
    gl.tick(NOW)
    assert calls == [] and "off" in gitsync.pull_answer(tmp_path / "data")["error"]


def test_a_failed_pull_is_answered_with_its_error(link, tmp_path, monkeypatch):
    gl, _, _ = link

    def broken(root, s, paths=None):
        raise gitsync.Blocked("local edits to results/LAB.md")
    monkeypatch.setattr(gitsync, "pull", broken)
    gitsync.ask_pull(tmp_path / "data")
    gl.tick(NOW)
    assert "local edits" in gitsync.pull_answer(tmp_path / "data")["error"]


def test_lab_sync_s_wait_ends_early_on_an_ask(tmp_path):
    waits = []

    class Stop(threading.Event):
        def wait(self, timeout=None):
            waits.append(timeout)
            if len(waits) == 2:
                gitsync.ask_pull(tmp_path)
            return False
    gitsync.lab_sync_wait(Stop(), 60, tmp_path, step_s=0.001)
    assert len(waits) == 2                                         # 60 s cut short by the ask


def test_the_lab_api_call_waits_for_lab_sync_s_answer(tmp_path):
    data = tmp_path / "data"

    def lab_sync_answers(_s):
        ask = gitsync.pull_asked(data)
        gitsync._answer(data, ask, {"result": {"changed": False, "from": "ccc", "to": "ccc"}})
    a = gitsync.pull_now(data, wait_s=3, poll_s=1, sleep=lab_sync_answers)
    assert a["result"]["to"] == "ccc"
    assert gitsync.pull_now(data, wait_s=2, poll_s=1, sleep=lambda s: None)["pending"]
    assert "pull_now" in lab_pages.CALLS and "pull_state" in lab_pages.CALLS


def test_the_pc_command_prints_what_the_vps_did(monkeypatch, capsys):
    from tradelab import cli
    from tradelab.dashboard import remote

    class Client:
        def __init__(self, url, token, timeout=20):
            self.n = 0

        def call(self, name, *a, **k):
            self.n += 1
            if name == "pull_now":
                return {"id": "x1", "asked_at": "t", "pending": True}
            return {"id": "x1", "result": {"changed": True, "from": "aaa", "to": "bbb", "code": True}}
    monkeypatch.setattr(remote, "LabClient", Client)
    monkeypatch.setattr(cli, "_load_dotenv", lambda: None)
    monkeypatch.setattr(cli.time, "sleep", lambda s: None)
    monkeypatch.setenv("LAB_VPS_HOST", "vps1")
    monkeypatch.setenv("LAB_TOKEN", "t")
    assert cli.main(["vps", "pull", "--wait", "30"]) == 0
    out = capsys.readouterr().out
    assert "aaa -> bbb" in out and "new code" in out


def test_the_pc_command_without_a_link_says_where_to_pull(monkeypatch, capsys):
    from tradelab import cli
    monkeypatch.setattr(cli, "_load_dotenv", lambda: None)
    monkeypatch.delenv("LAB_URL", raising=False)
    monkeypatch.delenv("LAB_VPS_HOST", raising=False)
    monkeypatch.delenv("LAB_TOKEN", raising=False)
    assert cli.main(["vps", "pull"]) == 2
    assert "no link to the VPS" in capsys.readouterr().out
