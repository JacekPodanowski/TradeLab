"""`tradelab doctor`: KEEPER.md Task 1's list from results/ (src/tradelab/doctor.py, T-108). One good set of files,
then each check broken in turn."""
from __future__ import annotations

import json
import subprocess
from datetime import datetime, timedelta, timezone

import pytest

from tradelab import doctor, vpsinfo

UTC = timezone.utc
NOW = datetime(2026, 10, 14, 12, 0, tzinfo=UTC)          # a Wednesday
SINCE = NOW - timedelta(hours=24)


class FakeSource(doctor.Source):
    where = "fake"

    def __init__(self, files: dict[str, str], times: dict[str, datetime] | None = None, lab_at: datetime | None = None):
        self.files, self.times, self.lab_at = files, times or {}, lab_at

    def read(self, path):
        return self.files.get(path)

    def changed_at(self, path):
        return self.times.get(path, NOW - timedelta(minutes=20)) if path in self.files else None

    def lab_commit_at(self):
        return self.lab_at

    def list(self, folder):
        return sorted(p for p in self.files if p.startswith(folder + "/"))


def facts(**over) -> dict:
    f = {"at": (NOW - timedelta(minutes=12)).isoformat(),
         "containers": [{"service": s, "state": "running", "health": "healthy" if s == "research" else None, "exit_code": 0,
                         "uptime_s": 86400, "restarts": 0, "cpu_pct": 10.0, "mem_mib": 100.0, "limit_mib": 512, "commit": None}
                        for s in ("analyzer", "db", "lab-sync", "research", "trader")],
         "disk": {"data_gb": 20.0, "data_limit_gb": 40, "disk_used_gb": 50.0, "disk_total_gb": 100.0},
         "checkout": {"branch": "main", "commit": "abc1234", "code_commit": "abc1234", "behind": 0,
                      "last_fetch": (NOW - timedelta(minutes=3)).isoformat(), "head_moved": None, "changed": 0,
                      "locks": [], "stale_locks": []},
         "code": {"research": "abc1234"},
         "cron": {"lab_ops": {"at": (NOW - timedelta(minutes=2)).isoformat(), "exit": 0, "seconds": 3},
                  "lab_watchdog": {"at": (NOW - timedelta(minutes=4)).isoformat(), "exit": 0, "seconds": 1},
                  "trader_autodeploy": {"at": (NOW - timedelta(minutes=53)).isoformat(), "exit": 0, "seconds": 2}},
         "trader": {"role": "primary", "online": True, "last_ok": (NOW - timedelta(minutes=1)).isoformat(), "mode": "trading",
                    "positions": 0, "orders": 0, "broker_connected": True, "bundle_applied": "f" * 12, "bundle_pending": None,
                    "lab_bundle": "f" * 12},
         "research": {"state": "on", "source": "default", "reason": None, "next_change": None, "updated_at": None,
                      "queue_tasks": 3, "queue_eta_h": 1.0, "cores_in_use": 4},
         "errors": {}}
    for k, v in over.items():
        f[k] = {**f[k], **v} if isinstance(v, dict) and isinstance(f[k], dict) else v
    return f


HEALTH = """# HEALTH 7d | uptime 99.0% | gaps 1 | reconnects 2 | orders 3 ok / 0 rejected
window 10-07 12:00 → 10-14 11:50 UTC (ends at the Trader's last collected row)

## GAPS (asleep, offline or stopped: bars not evaluated)
|start UTC|dur|why|positions affected|handled|
|10-12 10:54|8h24m|RESTART|0|none|
|10-14 09:00|0h10m|GAP|0|none|

## ERRORS (grouped)
|code|count|first|last|example|
|BROKER_LOST|27|10-05 15:22|10-12 10:54|TIMEOUT|

## JOURNAL
trades 80 | open 0 | dropped 0 | hash changes 0 | versions loaded 16

## BAR DATA (the Lab's M1 cache; topped up hourly; stale = over 2 h behind on a trading day)
last top-up 2026-10-14 11:18 UTC (through the Trader)
XAUUSD 59m | EURUSD 59m
stale: none
"""

LAB = """# LAB · 2026-10-14

- **code:** main @ abc1234 (the last src/ change)
- **workers:** lab-sync abc1234 · research abc1234 · analyzer abc1234 · dashboard 7d3ab9f (older: restarts by itself) · lab-api abc1234
- **last git error:** none
"""

ERRORS = f"""# VPS errors, last 24h
Written {NOW - timedelta(minutes=15):%Y-%m-%d %H:%M} UTC on the VPS from `docker compose logs --since 24h`.

1 group(s), 4 error(s) in total.

## 1. research · 4× · first 2026-10-14 01:00:00 UTC · last 2026-10-14 11:30:00 UTC
```text
ValueError: bad cell
```
"""

HARVESTER = """# HARVESTER: the free research agents

**Agent:** idle

| topic | state |
|---|---|
| `a` | queued |
| `b` | failed (2 tries): `tradelab research harvester rerun` runs it again |
"""


TESTS = (f"# TESTS\n\nWritten {NOW - timedelta(hours=9):%Y-%m-%d %H:%M} UTC, commit abc\n\n**Status:** green (all tests pass)\n"
         "**Counts:** 10 passed, 0 failed, 0 errors, 0 skipped\n")


AGENTS = "".join(f'{n}:\n  routine: "{c}"\n' for n, c in
                 [("inventor", "0 23 * * *"), ("keeper", "0 10,22 * * *"), ("executor", "0 1,7,12,17 * * *")]) + "researcher:\n  model: sonnet\n"


def raport(**last) -> str:
    """RAPORT.md with one entry per section, `last` = hours ago (a str = the entry's own text)."""
    out = ["# RAPORT"]
    for who, ago in last.items():
        at = ago if isinstance(ago, str) else f"{NOW - timedelta(hours=ago):%Y-%m-%d %H:%M}"
        out += [f"## {who.title()}", "", f"- {at} UTC · did things", ""]
    return "\n".join(out)


def good_files(f: dict | None = None) -> dict[str, str]:
    return {"results/LAB.md": LAB, "results/BRIEF.md": "# BRIEF\n", "results/HEALTH.md": HEALTH,
            "results/HARVESTER.md": HARVESTER, "results/ERRORS.md": ERRORS,
            "results/TESTS.md": TESTS, "control/agents.yaml": AGENTS, "RAPORT.md": raport(inventor=20, keeper=10, executor=5),
            vpsinfo.RESULT: vpsinfo.render(f or facts()),
            "results/ops/a.md": f"# ops a: stats\nOK (exit 0) | ran {NOW - timedelta(hours=2):%Y-%m-%d %H:%M} UTC on the VPS | 1 s\n",
            "results/ops/b.md": f"# ops b: rebuild service=research\nFAILED (refused) | ran {NOW - timedelta(hours=1):%Y-%m-%d %H:%M}"
                                " UTC on the VPS | 0 s\n",
            "results/ops/old.md": f"# ops old: logs\nFAILED (exit 1) | ran {NOW - timedelta(days=3):%Y-%m-%d %H:%M} UTC | 0 s\n"}


def checks(files=None, times=None, lab_at=NOW - timedelta(minutes=10)) -> dict[str, doctor.Check]:
    out = doctor.run(FakeSource(files if files is not None else good_files(), times, lab_at), NOW, SINCE)
    return {c.name: c for c in out}


def test_all_pass_on_good_files():
    cs = checks()
    assert [n for n, c in cs.items() if not c.ok] == []
    assert len(cs) == 23


def test_the_3_day_rule_fails_while_a_formation_waits_for_us():
    files = {**good_files(), "formations/a.yaml": "id: a\nstatus: needs_more_data\n"}
    c = checks(files, {"formations/a.yaml": NOW - timedelta(days=5)})["The 3-day rule: strategies and formations move"]
    assert not c.ok and "formation a [f_more_data]" in c.evidence and "tradelab waiting" in c.hint


def test_publishing_fails_after_an_hour():
    c = checks(lab_at=NOW - timedelta(hours=2))["Publishing"]
    assert not c.ok and "2.0 h old" in c.evidence and c.look == "git_status"


def test_late_report_fails():
    c = checks(times={"results/BRIEF.md": NOW - timedelta(hours=6)})["Report BRIEF.md on time"]
    assert not c.ok and "6.0 h old" in c.evidence and c.look == "logs service=analyzer"


def test_missing_report_fails():
    files = good_files()
    del files["results/HEALTH.md"]
    cs = checks(files)
    assert not cs["Report HEALTH.md on time"].ok and not cs["Trader (HEALTH.md)"].ok


def test_worker_behind_or_git_error_fails():
    files = good_files()
    files["results/LAB.md"] = LAB.replace("research abc1234", "research 702d2f9 (older: restarts by itself)").replace(
        "error:** none", "error:** pull: conflict")
    c = checks(files)["Lab workers on main's code"]
    assert not c.ok and "research on 702d2f9" in c.evidence and "pull: conflict" in c.evidence


def test_long_gap_in_trading_hours_fails_but_a_weekend_one_doesnt():
    files = good_files()
    files["results/HEALTH.md"] = HEALTH.replace("|10-14 09:00|0h10m|GAP|", "|10-14 09:00|0h45m|GAP|")
    c = checks(files)["Trader: no long gap since"]
    assert not c.ok and "GAP 0h45m from 10-14 09:00" in c.evidence
    assert doctor.trading_hours(datetime(2026, 10, 14, 9, tzinfo=UTC))
    assert not doctor.trading_hours(datetime(2026, 10, 17, 12, tzinfo=UTC))       # Saturday
    assert not doctor.trading_hours(datetime(2026, 10, 16, 22, tzinfo=UTC))       # Friday night


def test_new_trader_error_fails():
    files = good_files()
    files["results/HEALTH.md"] = HEALTH.replace("|10-05 15:22|10-12 10:54|", "|10-05 15:22|10-14 10:54|")
    c = checks(files)["Trader: errors not growing"]
    assert not c.ok and "BROKER_LOST 27×" in c.evidence


def test_stale_bars_fail():
    files = good_files()
    files["results/HEALTH.md"] = HEALTH.replace("stale: none", "stale: XAUUSD")
    assert not checks(files)["Trader: bar data fresh"].ok


def test_missing_or_old_snapshot_fails():
    files = good_files()
    del files[vpsinfo.RESULT]
    c = checks(files)["VPS snapshot (VPS.md)"]
    assert not c.ok and "missing" in c.evidence
    old = checks(good_files(facts(at=(NOW - timedelta(hours=1)).isoformat())))["VPS snapshot fresh"]
    assert not old.ok


def test_container_down_unhealthy_or_crash_looping_fails():
    f = facts()
    f["containers"][0].update(state="exited", exit_code=1)
    f["containers"][2].update(restarts=4, uptime_s=120)
    f["containers"][3].update(health="unhealthy")
    c = checks(good_files(f))["Containers running"]
    assert not c.ok and "analyzer exited (exit 1)" in c.evidence and "lab-sync 4 restarts" in c.evidence
    assert "research unhealthy" in c.evidence and c.look == "logs service=analyzer"


def test_container_at_memory_limit_fails():
    f = facts()
    f["containers"][1].update(mem_mib=500.0)
    c = checks(good_files(f))["No container at its memory limit"]
    assert not c.ok and "db 500 of 512 MiB" in c.evidence and c.look == "stats"


def test_data_over_80_percent_fails():
    c = checks(good_files(facts(disk={"data_gb": 33.0})))["Disk"]
    assert not c.ok and "over 80%" in c.evidence and c.look == "du"


def test_stale_lock_or_behind_fails():
    c = checks(good_files(facts(checkout={"stale_locks": ["index.lock"], "behind": 3,
                                          "last_fetch": (NOW - timedelta(hours=1)).isoformat()})))["VPS checkout follows main"]
    assert not c.ok and "index.lock" in c.evidence and "3 commit(s) behind" in c.evidence


def test_cron_late_or_failing_fails():
    c = checks(good_files(facts(cron={"lab_ops": {"at": (NOW - timedelta(minutes=42)).isoformat(), "exit": 0},
                                      "lab_watchdog": {"at": (NOW - timedelta(minutes=2)).isoformat(), "exit": 1},
                                      "trader_autodeploy": None})))["Cron jobs ran"]
    assert not c.ok
    assert "lab_ops last ran 30 min ago" in c.evidence and "lab_watchdog exited 1" in c.evidence
    assert "trader_autodeploy has no run recorded" in c.evidence


def test_trader_and_cron_are_judged_at_the_snapshot_not_at_the_doctor_run():
    # VPS.md is published every 15 min: a snapshot 12 min old that shows the Trader seen 1 min before it is healthy
    f = facts(trader={"last_ok": (NOW - timedelta(minutes=13)).isoformat()},
              cron={"lab_ops": {"at": (NOW - timedelta(minutes=12)).isoformat(), "exit": 0, "seconds": 1}})
    c = checks(good_files(f))
    assert c["Trader online, bundle the Lab's"].ok and c["Cron jobs ran"].ok


def test_trader_silent_or_bundle_different_fails():
    c = checks(good_files(facts(trader={"last_ok": (NOW - timedelta(minutes=30)).isoformat()})))["Trader online, bundle the Lab's"]
    assert not c.ok and "not reporting" in c.evidence and c.look == "trader_status"
    c = checks(good_files(facts(trader={"lab_bundle": "e" * 12})))["Trader online, bundle the Lab's"]
    assert not c.ok and "not the Lab's" in c.evidence and c.look == "bundle"


def test_old_error_list_or_a_burst_fails():
    files = good_files()
    files["results/ERRORS.md"] = ERRORS.replace(f"{NOW - timedelta(minutes=15):%H:%M}", f"{NOW - timedelta(hours=2):%H:%M}")
    assert not checks(files)["Error list fresh"].ok
    files = good_files()
    files["results/ERRORS.md"] = ERRORS.replace("research · 4×", "research · 40×")
    c = checks(files)["No error repeating now"]
    assert not c.ok and "research 40×" in c.evidence and c.look == "logs service=research lines=200"


def test_harvester_stuck_or_failing_topics_fails():
    files = good_files()
    files["results/HARVESTER.md"] = HARVESTER.replace("**Agent:** idle", f"**Agent:** running `x` since "
                                                      f"{NOW - timedelta(hours=3):%Y-%m-%dT%H:%M:%SZ}")
    assert not checks(files)["Harvester"].ok
    files["results/HARVESTER.md"] = HARVESTER + "| `c` | failed (2 tries): `tradelab research harvester rerun` runs it again |\n"
    c = checks(files)["Harvester"]
    assert not c.ok and "2 topics failed: b, c" in c.evidence


def test_a_failed_ops_answer_fails_a_refused_one_doesnt():
    files = good_files()
    files["results/ops/c.md"] = f"# ops c: logs service=x\nFAILED (exit 1) | ran {NOW - timedelta(hours=1):%Y-%m-%d %H:%M} UTC | 0 s\n"
    c = checks(files)["Ops answers"]
    assert not c.ok and c.evidence == "c: c: logs service=x exit 1"


def test_render_and_exit_code(capsys, monkeypatch, tmp_path):
    out = doctor.render([doctor.Check("A", True, "fine"), doctor.Check("B", False, "bad", "logs service=x", "then y")],
                        "fake", NOW, SINCE)
    assert "PASS  A: fine" in out and "FAIL  B: bad" in out
    assert "      look closer: tradelab ops ask logs service=x --wait" in out and "      (then y)" in out
    assert out.endswith("1 of 2 checks failed")
    monkeypatch.setattr(doctor, "source", lambda root, fetch, local: FakeSource(good_files(), lab_at=datetime.now(UTC)))

    class Later(datetime):                                      # doctor's clock two days after the fixtures' times
        @classmethod
        def now(cls, tz=None):
            return NOW + timedelta(days=2)
    monkeypatch.setattr(doctor, "datetime", Later)
    assert doctor.main(tmp_path) == 2                           # the fixtures' times are fixed: stale two days on
    assert "checks failed" in capsys.readouterr().out


def test_parse_since():
    assert doctor.parse_since("8h", NOW) == NOW - timedelta(hours=8)
    assert doctor.parse_since("2026-10-14T08:00", NOW) == datetime(2026, 10, 14, 8, tzinfo=UTC)
    assert doctor.parse_since(None, NOW) is None
    with pytest.raises(ValueError):
        doctor.parse_since("yesterday", NOW)


def test_reads_main_in_a_fresh_clone_without_docker_or_env(tmp_path):
    """A routine's view: a clone of a repo whose main holds results/, a working tree on another branch."""
    def git(cwd, *a):
        subprocess.run(["git", "-C", str(cwd), *a], check=True, capture_output=True,
                       env={**__import__("os").environ, "GIT_AUTHOR_NAME": "tradelab-lab", "GIT_AUTHOR_EMAIL": "l@x",
                            "GIT_COMMITTER_NAME": "tradelab-lab", "GIT_COMMITTER_EMAIL": "l@x"})
    origin = tmp_path / "origin"
    origin.mkdir()
    git(origin, "init", "-q", "-b", "main")
    (origin / "results").mkdir()
    for path, text in good_files(facts(at=datetime.now(UTC).isoformat())).items():
        (origin / path).parent.mkdir(parents=True, exist_ok=True)
        (origin / path).write_text(text, encoding="utf-8")
    git(origin, "add", "-A")
    git(origin, "commit", "-q", "-m", "lab: results 8")
    clone = tmp_path / "clone"
    git(tmp_path, "clone", "-q", str(origin), str(clone))
    git(clone, "checkout", "-q", "-b", "work")
    (clone / "results" / "LAB.md").unlink()                      # the branch's own tree doesn't matter
    src = doctor.source(clone)
    assert isinstance(src, doctor.GitSource) and src.where.startswith("origin/main @ ")
    assert src.read("results/LAB.md") == LAB and src.lab_commit_at() is not None
    assert "results/ops/a.md" in src.list("results/ops")
    cs = {c.name: c for c in doctor.run(src)}
    assert cs["Publishing"].ok and cs["VPS snapshot fresh"].ok and cs["Lab workers on main's code"].ok


def test_red_or_old_nightly_tests_fail():
    red = TESTS.replace("green (all tests pass)", "red (1 red)")
    c = checks({**good_files(), "results/TESTS.md": red})["Nightly tests (TESTS.md)"]
    assert not c.ok and "status red" in c.evidence and c.look == "pytest path=tests"
    old = checks(times={"results/TESTS.md": NOW - timedelta(hours=1)}, files={**good_files(), "results/TESTS.md": TESTS.replace(
        f"{NOW - timedelta(hours=9):%Y-%m-%d %H:%M}", f"{NOW - timedelta(hours=40):%Y-%m-%d %H:%M}")})["Nightly tests (TESTS.md)"]
    assert not old.ok and "limit 36 h" in old.evidence
    files = good_files()
    del files["results/TESTS.md"]
    assert not checks(files)["Nightly tests (TESTS.md)"].ok


def routine_check(report: str, agents: str = AGENTS) -> doctor.Check:
    return checks({**good_files(), "RAPORT.md": report, "control/agents.yaml": agents})["Every routine ran on schedule"]


def test_a_stale_routine_fails_with_its_name_and_last_entry():
    c = routine_check(raport(inventor=60, keeper=10, executor=5))
    assert not c.ok and "Inventor last wrote" in c.evidence and "limit 49 h" in c.evidence and "Keeper" not in c.evidence
    assert not routine_check(raport(inventor=1, keeper=26, executor=5)).ok          # twice a day: 25 h
    assert routine_check(raport(inventor=48, keeper=24, executor=12)).ok


def test_a_date_only_entry_counts_as_midnight():
    assert routine_check(raport(inventor="2026-10-13", keeper=1, executor=1)).ok                   # 36 h before NOW
    assert not routine_check(raport(inventor="2026-10-11", keeper=1, executor=1)).ok               # 60 h


def test_a_missing_section_fails_and_an_unscheduled_routine_is_skipped():
    c = routine_check(raport(inventor=1, keeper=1))
    assert not c.ok and "Executor has no dated entry" in c.evidence and "Researcher" not in c.evidence
    assert routine_check(raport(inventor=1, keeper=1), AGENTS.replace('"0 1,7,12,17 * * *"', '"0 1,7,12,17 * * *"\n  enabled: false')).ok
