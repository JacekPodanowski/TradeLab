"""Research mode schedule: state(config, now) is a pure function (TODO.md Task 5)."""
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import pytest
import yaml

from tradelab.research import config as rc
from tradelab.research.schedule import parse_hm, prune, state

UTC = timezone.utc
WAW = ZoneInfo("Europe/Warsaw")


def local(y, mo, d, h, mi=0):
    return datetime(y, mo, d, h, mi, tzinfo=WAW).astimezone(UTC)


def cfg(**kw):
    return {**rc.DEFAULT, **kw}


# 2026-09-28 is a Monday
def test_default_on_without_windows_is_always_on():
    st = state(cfg(), local(2026, 9, 28, 3))
    assert st.on and st.source == "default" and st.next_change is None


def test_default_on_with_quiet_hours_window():
    c = cfg(windows=[{"id": "w1", "days": ["mon", "tue", "wed", "thu", "fri"], "start": "09:00", "end": "16:00"}])
    assert not state(c, local(2026, 9, 28, 10)).on                       # Monday 10:00: quiet hours
    st = state(c, local(2026, 9, 28, 17))
    assert st.on and st.next_change == local(2026, 9, 29, 9)
    assert state(c, local(2026, 10, 3, 10)).on                           # Saturday: no window


def test_default_off_runs_only_inside_windows():
    c = cfg(default="off", windows=[{"id": "w1", "days": ["mon"], "start": "16:00", "end": "22:00"}])
    st = state(c, local(2026, 9, 28, 17))
    assert st.on and st.source == "window" and "Mon 16:00–22:00" in st.reason and st.next_change == local(2026, 9, 28, 22)
    assert not state(c, local(2026, 9, 28, 22)).on                       # the end is exclusive
    assert state(c, local(2026, 9, 28, 16)).on                           # the start is inclusive


def test_past_midnight_window_belongs_to_its_start_day():
    c = cfg(default="off", windows=[{"id": "w1", "days": ["fri"], "start": "22:00", "end": "02:00"}])
    assert state(c, local(2026, 10, 2, 23)).on                           # Friday 23:00
    assert state(c, local(2026, 10, 3, 1, 30)).on                        # Saturday 01:30, still Friday's window
    assert not state(c, local(2026, 10, 3, 2)).on
    assert not state(c, local(2026, 9, 28, 1)).on                        # Monday 01:00: no Sunday window


def test_24_00_is_allowed():
    c = cfg(default="off", windows=[{"id": "w1", "days": ["mon"], "start": "20:00", "end": "24:00"}])
    assert state(c, local(2026, 9, 28, 23, 59)).on and not state(c, local(2026, 9, 29, 0)).on
    assert parse_hm("24:00") == 1440
    with pytest.raises(ValueError):
        parse_hm("24:30")


def test_one_off_beats_recurring():
    c = cfg(default="off", windows=[{"id": "w1", "days": ["tue"], "start": "16:00", "end": "22:00"}],
            once=[{"id": "o1", "date": "2026-09-29", "start": "18:00", "end": "20:00", "state": "off"}])
    assert state(c, local(2026, 9, 29, 17)).on
    st = state(c, local(2026, 9, 29, 19))
    assert not st.on and st.source == "once"
    assert state(c, local(2026, 9, 29, 21)).on


def test_override_with_until_beats_everything():
    c = cfg(override={"state": "off", "until": "2026-09-28T22:00"})
    st = state(c, local(2026, 9, 28, 12))
    assert not st.on and st.source == "override" and "paused by hand until Mon 22:00" in st.reason
    assert st.next_change == local(2026, 9, 28, 22)
    assert state(c, local(2026, 9, 28, 22, 1)).on                        # ran out


def test_override_without_until_lasts_until_the_next_scheduled_change():
    c = cfg(default="off", windows=[{"id": "w1", "days": ["mon"], "start": "16:00", "end": "22:00"}],
            override={"state": "on", "set_at": "2026-09-28T10:00"})
    assert state(c, local(2026, 9, 28, 12)).on                           # forced on before the window
    assert state(c, local(2026, 9, 28, 17)).on                           # the window takes over at 16:00
    assert not state(c, local(2026, 9, 28, 23)).on                       # the override ended at 16:00, not 22:00


def test_override_without_until_and_nothing_scheduled_lasts_until_changed():
    c = cfg(override={"state": "off", "set_at": "2026-09-28T10:00"})
    st = state(c, local(2026, 12, 1, 10))
    assert not st.on and st.next_change is None and "until you change it" in st.reason


def test_dst_switch_keeps_local_wall_clock():
    c = cfg(default="off", windows=[{"id": "w1", "days": ["sat", "sun", "mon"], "start": "16:00", "end": "22:00"}])
    before = state(c, datetime(2026, 10, 24, 14, 30, tzinfo=UTC))       # Sat 16:30 CEST (UTC+2)
    after = state(c, datetime(2026, 10, 26, 15, 30, tzinfo=UTC))        # Mon 16:30 CET (UTC+1)
    assert before.on and after.on
    assert not state(c, datetime(2026, 10, 26, 14, 30, tzinfo=UTC)).on  # Mon 15:30 CET
    assert state(c, datetime(2026, 10, 25, 20, 30, tzinfo=UTC)).on      # Sun 21:30 CET, the switch day


def test_prune_removes_expired_one_offs_and_overrides():
    c = cfg(once=[{"id": "o1", "date": "2026-09-27", "start": "16:00", "end": "22:00"},
                  {"id": "o2", "date": "2026-09-30", "start": "16:00", "end": "22:00"}],
            override={"state": "off", "until": "2026-09-28T09:00"})
    new, changed = prune(c, local(2026, 9, 28, 12))
    assert changed and [w["id"] for w in new["once"]] == ["o2"] and new["override"] is None
    assert prune(new, local(2026, 9, 28, 12)) == (new, False)


def test_config_changes_round_trip_and_commit_only_that_file(tmp_path):
    import subprocess
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    (tmp_path / "other.txt").write_text("x")
    now = local(2026, 9, 28, 12)
    c = rc.load(tmp_path)
    c, wid = rc.add_window(c, "mon-fri", "16", "22")
    c, oid = rc.add_once(c, "today", "16:00", "22:00", state="on", now=now)
    c = rc.set_override(c, "off", rc.until_local("22:00", c["timezone"], now), now)
    assert rc.save(tmp_path, c, "test", commit=True)
    back = rc.load(tmp_path)
    assert back["default"] == "on" and back["windows"][0] == {"id": "w1", "days": ["mon", "tue", "wed", "thu", "fri"],
                                                              "start": "16:00", "end": "22:00"}
    assert back["once"][0]["date"] == "2026-09-28" and back["override"] == {"state": "off", "until": "2026-09-28T22:00"}
    text = (tmp_path / rc.REL).read_text()
    assert text.startswith("# Research mode") and yaml.safe_load(text)["default"] == "on"
    status = subprocess.run(["git", "-C", str(tmp_path), "status", "--porcelain"], capture_output=True, text=True).stdout
    assert "research.yaml" not in status and "other.txt" in status             # committed alone
    back = rc.remove_window(back, wid)
    assert back["windows"] == []
    with pytest.raises(rc.ConfigError):
        rc.remove_window(back, "w9")


def test_invalid_input_is_refused():
    c = rc.load(__import__("pathlib").Path("/nonexistent"))
    for bad in (lambda: rc.add_window(c, "mon", "25:00", "22:00"), lambda: rc.add_window(c, "funday", "10", "12"),
                lambda: rc.add_window(c, "mon", "10:00", "10:00"), lambda: rc.set_default(c, "maybe"),
                lambda: rc.parse_duration("soon"),
                lambda: rc.set_override(c, "off", local(2020, 1, 1, 1), local(2026, 9, 28, 1))):
        with pytest.raises((rc.ConfigError, ValueError)):
            bad()


def test_hand_written_yaml_with_bare_on_and_unquoted_times(tmp_path):
    (tmp_path / "control").mkdir()
    (tmp_path / rc.REL).write_text("timezone: UTC\ndefault: on\nwindows:\n  - {id: w1, days: [mon], start: 16:00, end: 22:00, state: off}\n")
    c = rc.load(tmp_path)
    assert c["default"] == "on" and c["windows"][0]["start"] == "16:00" and c["windows"][0]["state"] == "off"


def test_cli_helpers():
    now = local(2026, 9, 28, 23)
    assert rc.until_local("22:00", "Europe/Warsaw", now) == local(2026, 9, 29, 22)   # tomorrow, it's past 22:00
    assert rc.parse_days("sat-mon") == ["mon", "sat", "sun"] and rc.parse_days("all") == rc.DAYS
    assert rc.parse_duration("90m") == timedelta(minutes=90) and rc.parse_duration("2h") == timedelta(hours=2)
    assert str(rc.parse_date("tomorrow", "Europe/Warsaw", now)) == "2026-09-29"


def test_cli_status_shows_the_last_result_and_what_waits(tmp_path, monkeypatch, capsys):
    import json

    from tradelab.cli import main
    (tmp_path / "research").mkdir()
    (tmp_path / "research" / "status.json").write_text(json.dumps({
        "current_job": None, "idle_reason": "nothing to do", "updated_at": "2026-10-01T14:00:00+00:00",
        "last_result": {"kind": "backfill", "cell": "batch:x@v1|EURUSD|M5|1Y", "result": "done 6", "at": "t"},
        "waiting": {"evolver": "waits for 98 1Y/3Y backfill cells to run under the current cost model"}}))
    monkeypatch.setenv("TRADELAB_DATA", str(tmp_path))
    assert main(["research", "status"]) == 0
    out = capsys.readouterr().out
    assert "last: backfill batch:x@v1|EURUSD|M5|1Y -> done 6" in out and "waiting.evolver: waits for 98" in out


def test_asleep_is_research_off_and_never_a_broken_file(tmp_path):
    from tradelab.research.schedule import asleep
    (tmp_path / "control").mkdir()
    (tmp_path / "control" / "research.yaml").write_text('timezone: UTC\ndefault: "off"\n')
    assert asleep(tmp_path)
    (tmp_path / "control" / "research.yaml").write_text('timezone: UTC\ndefault: "on"\n')
    assert not asleep(tmp_path)
    (tmp_path / "control" / "research.yaml").write_text("timezone: [broken\n")
    assert not asleep(tmp_path)                                    # a file that can't be read never sleeps the Lab
