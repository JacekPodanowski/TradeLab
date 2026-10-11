"""The CLI on a PC that points at the VPS (T-103; cli._on_vps): the Lab's state comes from the VPS through the lab-api,
and a command that needs the Lab's files says where it runs instead of answering from the PC's empty data/."""
import pytest

from tradelab import cli
from tradelab.dashboard import remote


@pytest.fixture
def pc(monkeypatch):
    monkeypatch.setenv("LAB_MODE", "local")
    monkeypatch.setenv("LAB_VPS_HOST", "vps")
    monkeypatch.setenv("LAB_TOKEN", "t")
    monkeypatch.delenv("LAB_URL", raising=False)
    monkeypatch.delenv("TRADELAB_LOCAL", raising=False)
    monkeypatch.setattr(cli, "_load_dotenv", lambda: None)
    calls = []

    def call(self, name, *a, **k):
        calls.append((name, a, k))
        return {"research_data": {"state": {"on": True, "reason": "default on"},
                                  "worker": {"updated_at": "2026-10-11T12:00:00+00:00",
                                             "cores": [{"n": 1, "now": {"title": "backfill x", "progress": 0.5}},
                                                       {"n": 5, "pc": True, "now": {"title": "evolver u", "progress": None}}],
                                             "helper": {"online": True, "mode": "away", "cores": 6, "running": 1}}},
                "trader_summary": {"active": "primary", "traders": {"primary": {"url": "http://trader:8787",
                                                                                "online": False, "offline_since": "x",
                                                                                "last_error": "down"}}},
                "backfill_grid": {"cells": 3, "totals": {"done": 3}}}.get(name)
    monkeypatch.setattr(remote.LabClient, "call", call)
    return calls


def test_research_status_on_the_pc_is_the_vpss(pc, capsys):
    assert cli.main(["research", "status"]) == 0
    out = capsys.readouterr().out
    assert "VPS research ON: default on" in out and "core 1: backfill x (50%)" in out and "PC 5: evolver u" in out
    assert "PC helper: online, mode away, 6 cores, 1 running" in out


def test_pausing_from_the_pc_goes_to_the_vps(pc, capsys):
    assert cli.main(["research", "off", "--for", "2h"]) == 0
    assert pc[0] == ("research_op", ("override",), {"state": "off", "duration": "2h", "until": ""})
    cli.main(["research", "auto"])
    assert ("research_op", ("override_clear",), {}) in pc
    cli.main(["research", "backfill", "--next", "alpha@v2"])
    assert ("prioritize", ("alpha@v2",), {}) in pc and "VPS backfill: 3 cells" in capsys.readouterr().out


def test_trader_status_on_the_pc_is_the_vpss(pc, capsys):
    assert cli.main(["trader", "status"]) == 0
    out = capsys.readouterr().out
    assert "the VPS's view" in out and "OFFLINE since x: down" in out


def test_a_command_that_needs_the_labs_files_says_where_it_runs(pc, capsys):
    assert cli.main(["research", "jobs"]) == 2
    out = capsys.readouterr().out
    assert "This runs on the VPS" in out and "ssh vps1" in out and "tradelab ops ask research_status" in out
    assert not pc


def test_on_the_vps_or_with_tradelab_local_nothing_is_routed(pc, monkeypatch):
    seen = []
    monkeypatch.setattr(cli, "_research_jobs", lambda args: seen.append("local") or 0)
    monkeypatch.setattr(cli, "build_parser", _parser_with(cli.build_parser, "jobs", cli._research_jobs))
    monkeypatch.setenv("LAB_MODE", "vps")
    assert cli._lab_elsewhere() is None
    monkeypatch.setenv("LAB_MODE", "local")
    monkeypatch.setenv("TRADELAB_LOCAL", "1")
    assert cli.main(["research", "jobs"]) == 0 and seen == ["local"]


def _parser_with(build, action, fn):
    def b():
        p = build()
        sub = next(a for a in p._actions if a.dest == "command").choices["research"]
        sub_actions = next(a for a in sub._actions if a.dest == "action")
        sub_actions.choices[action].set_defaults(fn=fn)
        return p
    return b
