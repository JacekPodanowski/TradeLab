"""The Trader updates itself an hour after each Executor run, only when idle (scripts/trader_autodeploy.py)."""
import importlib.util
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("trader_autodeploy", ROOT / "scripts" / "trader_autodeploy.py")
D = importlib.util.module_from_spec(spec)
spec.loader.exec_module(D)
UTC = timezone.utc


def test_it_acts_only_an_hour_after_the_routine_runs():
    days = [datetime(2026, 10, 6, h, 7, tzinfo=UTC) for h in range(24)]
    assert [d.hour for d in days if D.due(d)] == [7, 9, 11, 15, 17, 23]
    warsaw = timezone(timedelta(hours=2))                            # the PC's local time, summer
    assert D.due(datetime(2026, 10, 6, 19, 7, tzinfo=warsaw))        # 17:07 UTC
    assert not D.due(datetime(2026, 10, 6, 16, 7, tzinfo=warsaw))    # 14:07 UTC


def test_it_restarts_only_on_new_code_and_an_idle_trader():
    assert D.decide("a,b", "a,b", True, "idle")[0] == "skip"
    assert D.decide("a,c", "a,b", False, "busy: 1 position(s), 0 pending order(s)") == \
        ("wait", "busy: 1 position(s), 0 pending order(s)")
    assert D.decide("a,c", "a,b", True, "idle")[0] == "deploy"
    assert D.decide("a,c", None, True, "idle")[0] == "deploy"        # an image built by hand: no label


def test_force_deploys_past_open_positions_and_plain_now_does_not(monkeypatch, tmp_path):
    monkeypatch.setattr(D, "lab_mode", lambda *a, **k: "vps")
    monkeypatch.setattr(D, "LOG", tmp_path / "log.txt")
    monkeypatch.setattr(D, "run", lambda cmd, **k: "c" * 12)
    monkeypatch.setattr(D, "fingerprint", lambda *a: "new")
    monkeypatch.setattr(D, "running_code", lambda: "old")
    monkeypatch.setattr(D, "idle", lambda: (False, "busy: 6 position(s), 0 pending order(s)"))
    deployed = []
    monkeypatch.setattr(D, "deploy", lambda fp, sha: deployed.append(fp))
    assert D.main(["--now"]) == 0 and deployed == []
    assert D.main(["--force"]) == 0 and deployed == ["new"]
    assert "FORCED" in (tmp_path / "log.txt").read_text()


def test_the_fingerprint_covers_the_traders_code_only():
    assert D.CODE_PATHS == ("src", "config", "Dockerfile", "pyproject.toml")   # config: in the image
    fp = D.fingerprint("HEAD")
    assert len(fp.split(",")) == 4 and "-" not in fp.split(",")


def test_a_build_folder_whose_worktree_record_is_gone_is_not_trusted(tmp_path, monkeypatch):
    stale = tmp_path / "trader-build"
    stale.mkdir()
    (stale / ".git").write_text("gitdir: C:/nowhere/.git/worktrees/trader-build\n")    # pruned elsewhere
    monkeypatch.setattr(D, "BUILD_DIR", stale)
    assert D._worktree_ok() is False                     # deploy() then deletes it and adds a fresh worktree
    monkeypatch.setattr(D, "BUILD_DIR", tmp_path / "missing")
    assert D._worktree_ok() is False


def test_the_vps_recreates_the_trader_service_of_the_labs_compose_file(tmp_path):
    env = tmp_path / ".env"
    env.write_text("BROKER=icmarkets\nLAB_MODE=vps\n", encoding="utf-8")
    assert D.lab_mode(env, environ={}) == "vps"
    assert D.lab_mode(env, environ={"LAB_MODE": "local"}) == "local"        # the environment wins
    assert D.lab_mode(tmp_path / "missing", environ={}) == "local"
    assert D.up_command("vps")[-4:] == ["up", "-d", "--no-build", "trader"]
    assert str(ROOT / "docker-compose.yml") in D.up_command("vps")
    assert D.up_command("local") == D.up_command("vps")         # one compose project everywhere (2026-10-10)
