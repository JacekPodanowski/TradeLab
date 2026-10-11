"""results/VPS.md: one look at the VPS (src/tradelab/vpsinfo.py, T-108)."""
from __future__ import annotations

import json
from datetime import datetime, timezone

from tradelab import errorlog, vpsinfo

NOW = datetime(2026, 10, 11, 16, 0, tzinfo=timezone.utc).timestamp()


def fake_run(calls=None):
    """docker compose ps / inspect / stats as the VPS answers them; git is not faked (the tmp repo has none)."""
    ps = [{"ID": "aaa111222333", "Service": "research", "State": "running", "ExitCode": 0},
          {"ID": "bbb111222333", "Service": "trader", "State": "running", "ExitCode": 0},
          {"ID": "ccc111222333", "Service": "harvester", "State": "exited", "ExitCode": 1}]
    inspect = [{"Id": "aaa111222333" + "0" * 52, "RestartCount": 0, "HostConfig": {"Memory": 3 * 2**30},
                "State": {"Status": "running", "StartedAt": "2026-10-11T14:00:00.123456789Z", "Health": {"Status": "healthy"}},
                "Config": {"Labels": {}}},
               {"Id": "bbb111222333" + "0" * 52, "RestartCount": 2, "HostConfig": {"Memory": 256 * 2**20},
                "State": {"Status": "running", "StartedAt": "2026-10-10T16:00:00Z"},
                "Config": {"Labels": {"tradelab.commit": "abcdef123456"}}},
               {"Id": "ccc111222333" + "0" * 52, "RestartCount": 5, "HostConfig": {"Memory": 0},
                "State": {"Status": "exited", "StartedAt": "2026-10-11T15:00:00Z"}, "Config": {"Labels": None}}]
    stats = [{"ID": "aaa111222333", "CPUPerc": "350.25%", "MemUsage": "1.5GiB / 3GiB"},
             {"ID": "bbb111222333", "CPUPerc": "0.50%", "MemUsage": "120MiB / 256MiB"}]

    def run(cmd):
        if calls is not None:
            calls.append(cmd)
        if cmd[:3] == ["docker", "compose", "ps"]:
            return 0, "\n".join(json.dumps(r) for r in ps)          # newer compose: one object a line
        if cmd[:2] == ["docker", "inspect"]:
            return 0, "\n".join(json.dumps(r) for r in inspect)
        if cmd[:2] == ["docker", "stats"]:
            return 0, "\n".join(json.dumps(r) for r in stats)
        return 1, ""
    return run


def lab(tmp_path):
    root = tmp_path
    d = root / "data"
    (d / "lab" / "code").mkdir(parents=True)
    (d / "lab" / "code" / "research.json").write_text(json.dumps({"commit": "702d2f9"}))
    (d / "research").mkdir()
    (d / "research" / "status.json").write_text(json.dumps({
        "state": "on", "source": "default", "reason": "on", "updated_at": "2026-10-11T15:59:00+00:00",
        "left": {"tasks": 12, "eta_s": 7200}, "resources": {"disk": {"used_gb": 20.5, "limit_gb": 40}}}))
    (d / "lab" / "traders.json").write_text(json.dumps({
        "active": "primary", "lab_bundle": {"sha256": "f" * 64},
        "traders": {"primary": {"online": True, "last_ok": "2026-10-11T15:59:30+00:00", "status": {
            "mode": "trading", "positions": [{"id": 1, "volume": 1}], "orders": 0, "broker": {"connected": True},
            "account": 12345678, "equity": 998361.5, "bundle": {"applied": {"sha256": "f" * 64}, "pending": None}}}}}))
    return root


def test_record_run_is_read_back(tmp_path):
    vpsinfo.record_run(tmp_path / "data", "lab_ops", 0, NOW - 3, now=NOW)
    assert vpsinfo.cron(tmp_path / "data")["lab_ops"] == {"at": "2026-10-11T16:00:00+00:00", "exit": 0, "seconds": 3.0}
    assert vpsinfo.cron(tmp_path / "data")["lab_watchdog"] is None


def test_containers_state_uptime_restarts_cpu_memory():
    cons = {c["service"]: c for c in vpsinfo.containers(fake_run(), NOW)}
    r = cons["research"]
    assert (r["state"], r["health"], r["uptime_s"], r["restarts"], r["cpu_pct"], r["mem_mib"], r["limit_mib"]) == \
        ("running", "healthy", 7200, 0, 350.25, 1536.0, 3072)
    assert cons["trader"]["commit"] == "abcdef123456" and cons["trader"]["uptime_s"] == 86400
    h = cons["harvester"]
    assert (h["state"], h["exit_code"], h["uptime_s"], h["restarts"], h["limit_mib"], h["mem_mib"]) == ("exited", 1, None, 5, None, None)


def test_no_docker_no_containers():
    assert vpsinfo.containers(lambda cmd: (1, ""), NOW) == []


def test_trader_has_no_account_or_money(tmp_path):
    t = vpsinfo.trader(lab(tmp_path) / "data")
    assert t == {"role": "primary", "online": True, "last_ok": "2026-10-11T15:59:30+00:00", "mode": "trading",
                 "positions": 1, "orders": 0, "broker_connected": True, "bundle_applied": "f" * 12, "bundle_pending": None,
                 "lab_bundle": "f" * 12}


def test_errors_read_from_errorlogs_own_file(tmp_path):
    """The contract with errorlog.py: VPS.md takes each service's newest group from the file ERRORS.md really is."""
    log = "\n".join([
        "research-1  | 2026-10-11T15:40:00.1Z Traceback (most recent call last):",
        'research-1  | 2026-10-11T15:40:00.1Z   File "x.py", line 3, in f',
        "research-1  | 2026-10-11T15:40:00.1Z ValueError: bad cell 17",
        "lab-sync-1  | 2026-10-11T14:00:00.0Z ERROR git: push rejected",
        "research-1  | 2026-10-11T13:00:00.0Z ERROR an older one"])
    (tmp_path / "results").mkdir()
    (tmp_path / "results" / "ERRORS.md").write_text(errorlog.render(errorlog.group(errorlog.find_errors(log))), encoding="utf-8")
    e = vpsinfo.errors(tmp_path)
    assert e["research"] == {"last": "2026-10-11 15:40:00", "count": 1, "line": "ValueError: bad cell 17"}
    assert e["lab-sync"]["line"] == "ERROR git: push rejected"


def test_render_and_parse_round_trip(tmp_path):
    root = lab(tmp_path)
    vpsinfo.record_run(root / "data", "lab_watchdog", 1, NOW - 60, now=NOW - 30)
    facts = vpsinfo.collect(root, fake_run(), NOW)
    text = vpsinfo.render(facts)
    assert vpsinfo.parse(text) == json.loads(json.dumps(facts))
    assert "**research** running (healthy) · up 2h 0m · restarts 0 · CPU 350.2% · mem 1536 MiB of 3072 MiB (50%)" in text
    assert "**harvester** exited exit 1" in text
    assert "data/: 20.5 GB of LAB_DISK_GB 40" in text
    assert "lab_watchdog: last 10-11 15:59 UTC (0m ago), exit 1" in text and "trader_autodeploy: no record yet" in text
    assert "1 position(s), 0 order(s)" in text and "the same" in text
    assert "ON (default: on) · queue 12 task(s), about 2.0 h" in text
    assert "12345678" not in text and "998361" not in text and "998,361" not in text


def test_write_masks_values_and_keeps_the_json(tmp_path):
    root = lab(tmp_path)
    (root / ".env").write_text("TRADER_TOKEN=supersecretvalue99\n")
    (root / "results").mkdir()
    (root / "results" / "ERRORS.md").write_text(
        "## 1. lab-sync · 3× · first 2026-10-11 10:00:00 UTC · last 2026-10-11 15:00:00 UTC\n```text\n"
        "ERROR login failed with supersecretvalue99 token=abc\n```\n", encoding="utf-8")
    secrets = errorlog.env_values(root)
    assert vpsinfo.write(root, fake_run(), mask=lambda t: errorlog.mask(t, secrets), now=NOW)
    text = (root / vpsinfo.RESULT).read_text(encoding="utf-8")
    assert "supersecretvalue99" not in text and "abc" not in text.split("```json")[0].split("lab-sync:")[-1]
    f = vpsinfo.parse(text)
    assert f is not None and "<hidden>" in f["errors"]["lab-sync"]["line"]


def test_write_only_when_stale(tmp_path):
    root = lab(tmp_path)
    assert vpsinfo.write(root, fake_run())
    assert not vpsinfo.write(root, fake_run())                    # just written: not before REFRESH_MIN
    assert vpsinfo.write(root, fake_run(), force=True)


def test_parse_of_a_broken_file_is_none():
    assert vpsinfo.parse("# VPS\nno facts") is None
    assert vpsinfo.parse(vpsinfo.FACTS_START + "\n{not json\n```") is None


def test_lab_ops_writes_vps_md_and_records_its_run(tmp_path, monkeypatch):
    """scripts/lab_ops.py on the VPS: ERRORS.md, then VPS.md, then its own run record (Docker and git faked away)."""
    import importlib.util
    import subprocess
    from pathlib import Path

    script = Path(__file__).resolve().parents[2] / "scripts" / "lab_ops.py"
    spec = importlib.util.spec_from_file_location("lab_ops_under_test", script)
    lab_ops = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lab_ops)
    repo = script.parents[1]

    def load(name, file):                                       # the repo's modules, by path, whatever ROOT says
        sp = importlib.util.spec_from_file_location(name, repo / "src" / "tradelab" / file)
        mod = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(mod)
        return mod
    monkeypatch.setattr(lab_ops, "ROOT", lab(tmp_path))
    monkeypatch.setattr(lab_ops, "load", load)
    (tmp_path / ".env").write_text("LAB_MODE=vps\n")
    monkeypatch.setattr(subprocess, "run", lambda *a, **k: subprocess.CompletedProcess(a[0], 1, "", "no docker here"))
    assert lab_ops.main() == 0
    text = (tmp_path / vpsinfo.RESULT).read_text(encoding="utf-8")
    assert vpsinfo.parse(text)["research"]["queue_tasks"] == 12
    assert json.loads((tmp_path / "data" / "lab" / "cron" / "lab_ops.json").read_text())["exit"] == 0
