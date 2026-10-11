"""A crashed Lab service starts again by itself (scripts/lab_watchdog.py), and a broken control/bot.yaml never
stops a worker (tradelab/botcfg.py): 2026-10-06, lab-sync was down 3 hours after a merge left conflict markers."""
import importlib.util
from pathlib import Path

from tradelab.botcfg import bot

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("lab_watchdog", ROOT / "scripts" / "lab_watchdog.py")
W = importlib.util.module_from_spec(spec)
spec.loader.exec_module(W)


def test_only_crashed_services_start_again():
    rows = [{"Service": "lab-sync", "State": "exited", "ExitCode": 1},          # crashed
            {"Service": "research", "State": "running", "ExitCode": 0},
            {"Service": "analyzer", "State": "exited", "ExitCode": 0},           # stopped by hand
            {"Service": "dashboard", "State": "exited", "ExitCode": 137},        # docker stop (SIGKILL)
            {"Service": "harvester", "State": "exited", "ExitCode": 143},        # docker stop (SIGTERM)
            {"Service": "db", "State": "restarting", "ExitCode": 1}]             # Docker is at it
    assert W.crashed(rows) == ["lab-sync"]


def test_rows_read_both_compose_output_formats(monkeypatch):
    class P:
        returncode, stdout = 0, '{"Service": "a", "State": "exited", "ExitCode": 2}\n{"Service": "b", "State": "running"}\n'
    monkeypatch.setattr(W, "run", lambda *a, **k: P)
    assert [r["Service"] for r in W.rows(["docker"])] == ["a", "b"]
    P.stdout = '[{"Service": "a", "State": "running"}]'
    assert [r["Service"] for r in W.rows(["docker"])] == ["a"]
    P.returncode = 1                                                              # Docker Desktop paused
    assert W.rows(["docker"]) is None


def test_a_broken_bot_yaml_keeps_the_last_good_settings(tmp_path):
    (tmp_path / "control").mkdir()
    p = tmp_path / "control" / "bot.yaml"
    p.write_text("lab: {status_every_s: 60}\n")
    assert bot(tmp_path)["lab"]["status_every_s"] == 60
    p.write_text("lab:\n<<<<<<< HEAD\n  status_every_s: 30\n=======\n")            # a merge in progress
    assert bot(tmp_path)["lab"]["status_every_s"] == 60
    p.unlink()
    assert bot(tmp_path) == {}


def test_the_snapshot_carries_health_and_the_rollback_runs_only_on_the_vps(monkeypatch):
    rows = [{"Service": "lab-api", "ID": "abcdef0123456789", "State": "running", "ExitCode": 0}]
    assert W.snapshot(rows, {"abcdef012345": (2, "unhealthy")})["lab-api"] == {
        "state": "running", "status": None, "exit_code": 0, "restarts": 2, "health": "unhealthy"}
    loaded = []
    monkeypatch.setattr(W, "load", lambda *a: loaded.append(a))
    monkeypatch.setattr(W, "lab_mode", lambda: "local")
    W.rollback({"lab-api": {}}, ["docker", "compose"])
    assert loaded == []                                                          # the PC never rolls back
