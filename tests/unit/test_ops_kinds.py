"""The ops kinds a routine looks after the VPS with (T-103; src/tradelab/ops.py): stats, restart (the allowlist, once
an hour, the Trader guard), research_sleep / research_wake, git_status, env_keys, bundle."""
import json
import subprocess
import time
from datetime import datetime, timezone

import pytest
import yaml

from tradelab import ops

from .test_ops import Fake, put, repo  # noqa: F401  (the fixture)


def run(repo, text, oid="t1"):
    return ops.execute(repo, oid, text)


@pytest.mark.parametrize("text, why", [
    ("kind: restart\nservice: dashboard\n", "service must be one of"),            # not a Lab service
    ("kind: restart\n", "restart takes service"),
    ("kind: research_sleep\nfor: 3h\n", "research_sleep takes for, reason"),
    ("kind: research_sleep\nfor: 25h\nreason: x\n", "1 minute to 24 h"),
    ("kind: research_sleep\nfor: soon\nreason: x\n", "like 30m or 3h"),
    ("kind: research_wake\nservice: db\n", "research_wake takes reason (optional)"),
    ("kind: stats\nlines: 5\n", "stats takes no arguments"),
    ("kind: shell\n", "kind must be one of"),
])
def test_new_kinds_are_validated_flat(repo, text, why):
    res = run(repo, text)
    assert res["status"] == "refused" and why in res["output"], res["output"]


def test_stats_and_restart_are_fixed_argument_lists_on_the_host(repo):
    assert ops.validate({"kind": "stats"}, repo)[1][:3] == ["docker", "stats", "--no-stream"]
    assert ops.validate({"kind": "restart", "service": "research"}, repo)[1] == ["docker", "compose", "restart", "research"]
    assert {ops.WHERE[k] for k in ("stats", "restart", "git_status", "env_keys")} == {"host"}
    assert {ops.WHERE[k] for k in ("research_sleep", "research_wake", "bundle")} == {"container"}


def test_restart_at_most_once_an_hour_each(repo):
    calls = []

    def docker(cmd):
        calls.append(cmd)
        return 0, ""
    data = repo / "data"
    assert ops.restart(repo, data, {"service": "research"}, docker, now=10_000)[0]
    ok, status, out = ops.restart(repo, data, {"service": "research"}, docker, now=10_000 + 1800)
    assert not ok and status == "refused" and "30 min ago" in out
    assert ops.restart(repo, data, {"service": "db"}, docker, now=10_000 + 1800)[0]       # another service may
    assert ops.restart(repo, data, {"service": "research"}, docker, now=10_000 + 3600)[0]
    assert calls == [["docker", "compose", "restart", s] for s in ("research", "db", "research")]


def traders(repo, positions=(), orders=0, age_s=30, online=True):
    p = repo / "data" / "lab" / "traders.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    last = datetime.fromtimestamp(time.time() - age_s, timezone.utc).isoformat()
    p.write_text(json.dumps({"active": "primary", "traders": {"primary": {
        "online": online, "last_ok": last, "status": {"positions": list(positions), "orders": orders}}}}))


def test_the_trader_is_never_restarted_while_it_holds_positions_or_cant_be_seen(repo):
    data = repo / "data"
    assert "can't be read" in ops.trader_guard(data)
    traders(repo, positions=[{"symbol": "XAUUSD"}])
    assert "1 position(s)" in ops.trader_guard(data)
    traders(repo, orders=2)
    assert "2 order(s)" in ops.trader_guard(data)
    traders(repo, age_s=900)
    assert "not fresh" in ops.trader_guard(data)
    traders(repo, online=False)
    assert "not fresh" in ops.trader_guard(data)
    traders(repo)
    assert ops.trader_guard(data) is None
    traders(repo, positions=[{"symbol": "EURUSD"}])
    called = []
    ok, status, out = ops.restart(repo, data, {"service": "trader"}, lambda c: called.append(c) or (0, ""))
    assert not ok and status == "refused" and "position" in out and not called


def test_env_keys_lists_names_never_values(repo):
    (repo / ".env").write_text("# c\nLAB_TOKEN=s3cr3t-value\nEMPTY=\nexport BROKER='ic'\nnot a line\n")
    ok, out = ops.env_keys(repo)
    assert ok and "LAB_TOKEN (set)" in out and "EMPTY (empty)" in out and "BROKER (set)" in out
    assert "s3cr3t" not in out and "ic" not in out.replace("icmarkets", "") and ".env.vps: missing" in out


def test_git_status_shows_branch_commits_and_stale_locks(tmp_path):
    subprocess.run(["git", "init", "-q", "-b", "main", str(tmp_path)], check=True)
    (tmp_path / "a.txt").write_text("x")
    for args in (["add", "a.txt"], ["-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "first"]):
        subprocess.run(["git", "-C", str(tmp_path), *args], check=True)
    ok, out = ops.git_status(tmp_path)
    assert ok and "## main" in out and "first" in out and "lock files: none" in out
    (tmp_path / ".git" / "index.lock").write_text("")
    ok, out = ops.git_status(tmp_path, now=time.time() + 600)
    assert not ok and "index.lock (10 min old)" in out


def test_research_sleep_and_wake_write_the_vps_pause_with_the_reason(repo):
    res = run(repo, "kind: research_sleep\nfor: 2h\nreason: disk almost full\n", oid="sl1")
    assert res["ok"], res["output"]
    o = yaml.safe_load((repo / "control" / "research.yaml").read_text())["override"]
    assert o["state"] == "off" and "until" in o and "ops sl1: disk almost full" in res["output"]
    res = run(repo, "kind: research_wake\nreason: disk freed\n", oid="wk1")
    assert res["ok"] and yaml.safe_load((repo / "control" / "research.yaml").read_text())["override"] is None


def test_bundle_compares_the_labs_hash_with_the_traders(repo, monkeypatch):
    from tradelab.sync import lab as lab_mod
    monkeypatch.setattr(lab_mod.Lab, "bundle", lambda self: {"sha256": "a" * 64})
    monkeypatch.setattr(lab_mod.Lab, "summary", lambda self: {"active": "primary", "traders": {"primary": {
        "last_ok": "2026-10-11T12:00:00+00:00", "status": {"bundle": {"applied": {"sha256": "b" * 64}, "pending": None}}}}})
    res = run(repo, "kind: bundle\n")
    assert not res["ok"] and "DIFFERENT" in res["output"] and "aaaaaaaaaaaa" in res["output"]
    monkeypatch.setattr(lab_mod.Lab, "summary", lambda self: {"active": "primary", "traders": {"primary": {
        "status": {"bundle": {"applied": {"sha256": "a" * 64}}}}}})
    res = run(repo, "kind: bundle\n")
    assert res["ok"] and "the same" in res["output"]


def test_a_restart_file_runs_on_the_host_runner_once(repo, monkeypatch):
    f = Fake()
    monkeypatch.setattr(ops.subprocess, "run", f)
    put(repo, "r1", "kind: restart\nservice: lab-api\n")
    assert ops.run_pending(repo, repo / "data", "container") == []
    assert ops.run_pending(repo, repo / "data", "host") == ["r1"]
    assert f.calls == [["docker", "compose", "restart", "lab-api"]]
    assert "OK" in (repo / "results" / "ops" / "r1.md").read_text()


def test_answers_never_carry_the_account_number_or_money():
    out = ops.redact("broker icmarkets: connected · account 10119668 equity 998361.43\nbalance: 1,000,000.00 · positions 0")
    assert "10119668" not in out and "998361" not in out and "1,000,000" not in out and "positions 0" in out


def test_harvester_ping_is_a_host_kind_with_a_fixed_command(tmp_path):
    from tradelab import ops
    kind, cmd = ops.validate({"kind": "harvester_ping"}, tmp_path)
    assert ops.WHERE[kind] == "host"
    assert cmd == ["docker", "compose", "exec", "-T", "harvester", "python", "-m", "tradelab.research.harvester", "ping"]
    with pytest.raises(ops.OpsError):
        ops.validate({"kind": "harvester_ping", "service": "db"}, tmp_path)


def test_harvester_rerun_takes_an_optional_topic_id(tmp_path):
    from tradelab import ops
    base = ["docker", "compose", "exec", "-T", "harvester", "python", "-m", "tradelab.research.harvester", "rerun"]
    assert ops.validate({"kind": "harvester_rerun"}, tmp_path)[1] == base
    assert ops.validate({"kind": "harvester_rerun", "topic": "tv-nas100"}, tmp_path)[1] == base + ["tv-nas100"]
    with pytest.raises(ops.OpsError):
        ops.validate({"kind": "harvester_rerun", "topic": "x; rm -rf"}, tmp_path)
