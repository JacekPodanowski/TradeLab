"""Research page (TODO.md Task 6) and Trader page (Task 4): render, write control/research.yaml, commit only it."""
import json
import re
import subprocess

import pytest
import yaml

from .conftest import check_shape

HX = {"HX-Request": "true"}


@pytest.fixture
def repo(tmp_path):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    d = tmp_path / "strategies" / "alpha"
    d.mkdir(parents=True)
    (d / "v1.tsf.yaml").write_text("meta: {id: alpha, version: 1}\nmarket: {symbols: [EURUSD], timeframes: [H1]}\n")
    (tmp_path / "control").mkdir()
    (tmp_path / "unrelated.txt").write_text("x")
    return tmp_path


@pytest.fixture
def rc_client(make_client, repo):
    return make_client(repo_root=repo)


def research_yaml(repo):
    return yaml.safe_load((repo / "control/research.yaml").read_text())


def test_nav_has_trader_and_research(client):
    html = client.get("/").text
    assert 'href="#trader"' in html and 'href="#research"' in html


def test_research_page_renders(rc_client):
    html = rc_client.get("/p/research").text
    for needle in ("Research mode", "ON", "default on", "Quick actions", "This PC", "Pause VPS research", "12 h",
                   "Resume VPS research", "hx-confirm=",
                   "Backfill", "alpha", "Run next", 'id="researchCores" data-morph', "isn't reporting"):
        assert needle in html, needle
    for gone in ("This week", "Recurring windows", "One-off windows", "Follow schedule", 'name="until"'):
        assert gone not in html, gone                    # the schedule stays in the file and the API, off the page


def test_pause_writes_the_file_and_commits_only_it(rc_client, repo):
    res = rc_client.post("/p/research/override", data={"state": "off", "duration": "3h"}, headers=HX)
    assert res.status_code == 200 and "PAUSED" in res.text and "Saved" in res.text
    assert research_yaml(repo)["override"]["state"] == "off"
    log = subprocess.run(["git", "-C", str(repo), "log", "--name-only", "--format=%s"], capture_output=True, text=True).stdout
    assert "research: pause by hand (owner, web panel)" in log and "unrelated.txt" not in log
    assert "PAUSED" not in rc_client.post("/p/research/override/clear", headers=HX).text.split("rs-big")[1][:80]


def test_the_top_bars_zzz_sleeps_this_pcs_helper_for_two_hours_not_the_vps(rc_client, repo):
    from tradelab.research import helper
    res = rc_client.post("/p/meditate", data={"on": "true"}, headers=HX)
    assert res.status_code == 200
    med = re.search(r'id="medData" hidden data-left="(\d+)" data-until="[^"]+" hx-swap-oob="true"', res.text)
    assert med and 7190 <= int(med.group(1)) <= 7200
    assert helper.sleep_state(repo / "data")["why"] == "meditate"
    assert not (repo / "control" / "research.yaml").exists()       # the VPS's research isn't touched
    assert "asleep until" in rc_client.get("/p/helper").text
    res = rc_client.post("/p/meditate", data={"on": "false"}, headers=HX)
    assert 'id="medData" hidden hx-swap-oob="true"' in res.text and helper.sleep_state(repo / "data") is None


def test_waking_this_pc_leaves_the_vps_pause_alone(rc_client, repo):
    rc_client.post("/p/research/override", data={"state": "off", "duration": "3h"}, headers=HX)
    rc_client.post("/p/meditate", data={"on": "false"}, headers=HX)
    assert research_yaml(repo)["override"]["state"] == "off"
    assert rc_client.post("/p/meditate", data={"on": "true"}).status_code == 403


def test_meditate_json_api(rc_client, repo):
    assert rc_client.post("/api/research/meditate").json()["meditation"]["left_s"] > 7000
    assert rc_client.delete("/api/research/meditate").json()["meditation"] is None


def test_windows_add_and_delete(rc_client, repo):
    # the page no longer lists the windows (owner, 2026-10-05: only a sleep mode there); the API still keeps them
    res = rc_client.post("/p/research/windows", data={"days": ["mon", "tue"], "start": "09:00", "end": "16:00"}, headers=HX)
    assert res.status_code == 200
    assert research_yaml(repo)["windows"][0]["days"] == ["mon", "tue"]
    rc_client.post("/p/research/windows", data={"date": "2030-01-02", "start": "16:00", "end": "22:00", "state": "on"}, headers=HX)
    assert research_yaml(repo)["once"][0]["id"] == "o1"
    rc_client.post("/p/research/windows/w1/delete", headers=HX)
    assert research_yaml(repo)["windows"] == []


def test_invalid_input_shows_an_error_and_changes_nothing(rc_client, repo):
    res = rc_client.post("/p/research/windows", data={"days": ["mon"], "start": "25:00", "end": "16:00"}, headers=HX)
    assert res.status_code == 200 and "err" in res.text and "not a time of day" in res.text
    assert not (repo / "control/research.yaml").exists()
    assert rc_client.post("/p/research/windows", data={"start": "09:00", "end": "10:00"}, headers=HX).text.count("pick at least one day")


def test_htmx_posts_need_the_panel(rc_client):
    assert rc_client.post("/p/research/override", data={"state": "off"}).status_code == 403


def test_json_api(rc_client, repo):
    data = rc_client.get("/api/research").json()
    check_shape(data, {"config": {"timezone": str, "default": str, "windows": list, "once": list},
                       "state": {"state": str, "on": bool, "reason": str, "source": str},
                       "backfill": {"rows": list, "cells": int, "totals": dict, "engine": bool}, "worker_stale": bool})
    assert rc_client.post("/api/research/override", json={"state": "off", "until": "2099-01-01T10:00"}).json()["state"]["on"] is False
    assert rc_client.delete("/api/research/override").json()["state"]["on"] is True
    got = rc_client.post("/api/research/windows", json={"days": ["sat", "sun"], "start": "10:00", "end": "12:00"}).json()
    assert got["config"]["windows"][0]["id"] == "w1"
    assert rc_client.delete("/api/research/windows/w1").json()["config"]["windows"] == []
    assert rc_client.put("/api/research/default", json={"default": "off"}).json()["config"]["default"] == "off"
    assert rc_client.put("/api/research/default", json={"default": "maybe"}).status_code == 422
    assert rc_client.post("/api/research/windows", json={"days": ["mon"], "start": "10:00", "end": "10:00"}).status_code == 422
    assert rc_client.post("/api/research/backfill/priority", json={"strategy": "alpha", "version": 1}).json()["priority"] == ["alpha@v1"]
    assert rc_client.put("/api/research/default", json={"default": "on"}, headers={"Origin": "https://evil.example"}).status_code == 403


def test_backfill_grid_renders_from_state(rc_client, repo):
    from tradelab.backtest.engine import COSTS_V
    state = {"cells": {f"alpha@v1|EURUSD|H1|{p}": {"state": "done", "summary": {"r": 2.5, "trades": 7, "costs_v": COSTS_V},
                                                  "period_end": None} for p in ("1Y",)}, "priority": [], "known": ["alpha@v1"]}
    from tradelab.research.backfill import period_range
    from datetime import datetime, timezone
    state["cells"]["alpha@v1|EURUSD|H1|1Y"]["period_end"] = period_range("1Y", datetime.now(timezone.utc))[1].isoformat()
    d = repo / "data/research/backfill"
    d.mkdir(parents=True)
    (d / "state.json").write_text(json.dumps(state))
    html = rc_client.get("/p/research").text
    assert "+2.50R · 7 tr" in html and "0/1 empty" in html and "0/1 held" in html and "<th>10Y</th>" in html
    state["cells"]["alpha@v1|EURUSD|H1|1Y"]["summary"].pop("costs_v")          # measured under cost model 1
    (d / "state.json").write_text(json.dumps(state))
    html = rc_client.get("/p/research").text
    assert "0/1 stale" in html and "+2.50R" not in html                          # rerun pending, old numbers hidden


def test_trader_page_without_trader(rc_client, monkeypatch):
    monkeypatch.delenv("TRADER_URL", raising=False)
    assert "No Trader configured" in rc_client.get("/p/trader").text


def test_trader_page_shows_lab_state(rc_client, repo, monkeypatch):
    monkeypatch.setenv("TRADER_URL", "http://127.0.0.1:9")
    monkeypatch.setenv("TRADER_TOKEN", "x" * 20)
    status = {"node": "vps1", "mode": "trading", "mode_reason": "start mode", "heartbeat_age_s": 3.0,
              "broker": {"name": "icmarkets", "connected": True, "error": None, "latency_ms": 12.0},
              "account": {"login": "5100100", "demo": True, "currency": "USD", "balance": 1e6, "equity": 1000050.0},
              "positions": [], "orders": 0, "can_open": False, "can_open_reason": "no settings bundle applied yet",
              "bundle": {"applied": None, "pending": None}, "journal": {"uncollected": 5, "oldest_uncollected": "2026-09-29T10:00:00+00:00"},
              "disk": {"used_pct": 41.0}, "flags": [], "engine": "not built yet"}
    (repo / "data/lab").mkdir(parents=True)
    (repo / "data/lab/traders.json").write_text(json.dumps({"active": "primary", "traders": {"primary": {
        "url": "http://127.0.0.1:9", "online": True, "last_ok": "2026-09-29T10:00:00+00:00", "status": status}}}))
    html = rc_client.get("/p/trader").text
    for needle in ("TRADING", "vps1", "icmarkets", "5100100 demo", "5 rows", "Collect trades", "Send settings"):
        assert needle in html, needle
    res = rc_client.post("/p/trader/check", headers=HX)
    assert res.status_code == 200 and "OFFLINE" in res.text
    assert rc_client.post("/api/trader/pull").status_code == 502


# ---------------- Formations page (owner, 2026-10-06) ----------------
def _formation(repo, fid, status, results=None, folder="formations"):
    from tradelab.formations.study import STUDY_V
    d = repo / folder
    d.mkdir(parents=True, exist_ok=True)
    f = {"formation": "1", "id": fid, "name": fid.replace("_", " "), "kind": "reversal",
         "source": {"type": "paper", "ref": "Someone (2020)", "summary": "s"}, "description": f"{fid} described",
         "market": {"symbols": ["EURUSD", "GBPUSD", "XAUUSD", "NAS100"], "timeframes": ["H1"]},
         "detect": {"long": "close > open"}, "claim": {"horizon": "4h", "direction": "with", "move_atr": 1.5},
         "status": status}
    if results is not None:
        f["results"] = {"study_v": STUDY_V, "tested": "2026-10-06", **results}
    (d / f"{fid}.yaml").write_text(yaml.safe_dump(f, sort_keys=False), encoding="utf-8")


def test_formations_page_shows_each_verdict_and_what_comes_next(rc_client, repo):
    _formation(repo, "good_one", "confirmed", {"events": 400, "excess_r": 0.21, "ci": [0.1, 0.32], "q": 0.01,
               "backtest": {"trades": 400, "e_r": 0.12, "ci": [0.03, 0.21], "pf": 1.3, "total_r": 48.0},
               "why": "edge +0.21 R (q 0.010), +0.12R/trade after costs"})
    _formation(repo, "real_move", "needs_more_data", {"events": 300, "excess_r": 0.15, "ci": [0.05, 0.25], "q": 0.04,
               "backtest": {"trades": 300, "e_r": 0.02, "ci": [-0.05, 0.09], "pf": 1.0, "total_r": 6.0},
               "why": "edge +0.15 R (q 0.040), +0.02R/trade, CI spans 0"})
    _formation(repo, "flat_one", "needs_more_data", {"events": 900, "excess_r": 0.01, "ci": [-0.08, 0.12], "q": 0.9,
               "backtest": {"trades": 900, "e_r": -0.03, "ci": [-0.09, 0.03], "screen": True},
               "why": "inconclusive: excess +0.01 R, q 0.900"})
    _formation(repo, "old_study", "needs_more_data", {"events": 200, "excess_atr": 0.3, "ci": [-0.1, 0.7], "study_v": 1})
    _formation(repo, "fresh", "untested")
    _formation(repo, "gone", "rejected", {"events": 500, "excess_r": -0.01, "why": "no edge"}, folder="formations/archive")
    html = rc_client.get("/p/formations").text
    assert 'href="#formations"' in rc_client.get("/").text
    order = [html.index(f"<b title=\"{n.replace('_', ' ')}\">{n}</b>") for n in ("good_one", "real_move", "flat_one", "fresh")]
    assert order == sorted(order)                                       # confirmed first, best excess first
    for needle in ("build a strategy", "strategy: better exits", "no more data: strategy or archive", "re-test queued",
                   "test queued", "+0.210", "R/tr · 400 tr", "screen", "EURUSD GBPUSD XAUUSD", "+1",
                   "edge +0.21 R (q 0.010)", "Someone (2020)"):
        assert needle in html, needle
    assert "gone" not in html and "Archived" not in html                # archived formations aren't shown (owner)
    assert "ATR" in html.split("old_study")[1][:600]                    # an older study's value keeps its unit


def test_formations_page_without_formations(rc_client):
    assert "No formations under test" in rc_client.get("/p/formations").text


def _core_status(seq=7):
    """data/research/status.json as the research scheduler writes it (research/scheduler.Scheduler.status)."""
    import datetime as dt
    now = {"title": "backfill index_orb@v1 NAS100 M15 10Y", "lane": "backtests", "kind": "backfill", "helping": False,
           "progress": 0.4, "started_at": "2026-10-06T10:00:00+00:00"}
    cores = [{"n": 1, "lane": "backtests", "now": now, "stopped": None,
              "next": [{"title": "backfill a 1Y", "lane": "backtests"}, {"title": "backfill b 1Y", "lane": "backtests"},
                       {"title": "backfill c 1Y", "lane": "backtests"}, {"title": "backfill d 1Y", "lane": "backtests"}]},
             {"n": 2, "lane": "formations", "now": {**now, "title": "test double_bottom_top", "lane": "formations",
                                                     "progress": None}, "stopped": None, "next": []},
             {"n": 3, "lane": "evolver", "now": {**now, "title": "backfill index_orb@v1 NAS100 M15 5Y", "helping": True},
              "stopped": None, "next": [{"title": "backfill a 1Y", "lane": "backtests"}]},
             {"n": 4, "lane": "knowledge", "now": None, "stopped": None,
              "next": [{"title": "job placebo-orb: index_orb@v1 base NAS100 M15 5Y", "lane": "knowledge"}]},
             {"n": 5, "lane": None, "now": None, "stopped": {"title": "evolver index_orb@v1 candidates: C3 NAS100 M15 is",
                                                             "lane": "evolver", "progress": 0.6, "saved": True},
              "next": []}]
    return {"state": "on", "idle_reason": None, "updated_at": dt.datetime.now(dt.timezone.utc).isoformat(), "seq": seq,
            "run": "20261006100000", "cores": cores, "cores_limit": 5, "cores_in_use": 3, "asleep": False,
            "workers": True, "jobs_running": [c["now"] for c in cores if c["now"]], "lanes": {}}


def _write(repo, st):
    p = repo / "data" / "research" / "status.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(st))


def test_research_status_shows_the_cores_working(rc_client, repo):
    _write(repo, _core_status())
    html = rc_client.get("/p/research/status").text
    assert "3 of 5" in html and "working" in html


def test_the_cores_card_shows_the_tasks_left_and_when_all_are_done(rc_client, repo):
    from tradelab.dashboard.lab_pages import tasks_left
    st = {**_core_status(), "updated_at": "2026-10-06T16:00:00+00:00",
          "left": {"tasks": 1234, "by_lane": {"backtests": 1200, "evolver": 34}, "unknown": [], "eta_s": 3 * 3600 + 1200}}
    got = tasks_left(st, "UTC")
    assert got["text"] == "1,234 tasks left · done in ~3 h 20 min (19:20)"
    assert "backtests 1,200" in got["title"] and "current stage" in got["title"]
    part = tasks_left({**st, "left": {**st["left"], "unknown": ["evolver"]}}, "UTC")
    assert part["text"].endswith("done in ~3 h 20 min (19:20)") and "mean pace" in part["title"]
    assert tasks_left({**st, "left": {**st["left"], "eta_s": None}}, "UTC")["text"].endswith("after the first tasks end")
    assert tasks_left(st, "UTC", on=False)["text"] == "1,234 tasks left · asleep"
    assert tasks_left({**st, "left": {"tasks": 0}}, "UTC")["text"] == "no tasks left" and tasks_left(_core_status(), "UTC") is None
    _write(repo, {**st, "updated_at": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat()})
    for html in (rc_client.get("/p/research/cores").text, rc_client.get("/p/research/status").text):
        assert "1,234 tasks left · done in ~3 h 20 min" in html and "3 of 5" not in html


def test_core_columns_show_what_the_scheduler_wrote():
    from tradelab.dashboard.lab_pages import core_columns
    cols = core_columns(_core_status())
    assert [c["n"] for c in cols] == [1, 2, 3, 4, 5] and [c["lane"] for c in cols] == \
        ["backtests", "formations", "evolver", "knowledge", None]
    assert cols[0]["now"]["title"].startswith("backfill index_orb") and len(cols[0]["next"]) == 3   # up to 3 next
    assert cols[2]["now"]["helping"] and cols[3]["now"] is None
    assert cols[4]["stopped"] is None                                     # awake: a stopped task isn't shown
    asleep = core_columns(_core_status(), on=False)
    assert asleep[0]["next"] == [] and asleep[4]["stopped"]["title"].startswith("evolver")
    assert core_columns({"cores": {"limit": 5, "in_use": 1}}) == []      # a status from before the scheduler


def test_the_research_page_shows_the_cores_live(rc_client, repo):
    _write(repo, _core_status(seq=7))
    for html in (rc_client.get("/p/research").text, rc_client.get("/p/research/cores").text):
        for needle in ("Core 1", "Core 5", "any lane", "helping backtests", "backfill a 1Y", "test double_bottom_top",
                       "job placebo-orb", "3 of 5 in use", 'hx-trigger="every 2s [!document.hidden]"', "since 10:00"):
            assert needle in html, needle
    v = re.search(r'/p/research/cores\?v=([^"]+)"', rc_client.get("/p/research/cores").text).group(1)
    assert v.startswith("20261006100000.7.1%7C")                                    # + this PC's work line
    assert rc_client.get(f"/p/research/cores?v={v}").status_code == 204          # nothing changed: htmx keeps it
    _write(repo, _core_status(seq=8))
    r = rc_client.get(f"/p/research/cores?v={v}")
    assert r.status_code == 200 and "?v=20261006100000.8.1%7C" in r.text            # a change: the new card


def test_asleep_the_cores_show_the_stopped_tasks_grey_with_a_zzz(rc_client, repo):
    (repo / "control" / "research.yaml").write_text('timezone: UTC\ndefault: "off"\n')
    st = {**_core_status(), "state": "off", "asleep": True, "workers": False, "cores_in_use": 0}
    for c in st["cores"]:
        c["now"], c["next"] = None, []
    st["cores"][0]["stopped"] = {"title": "backfill index_orb@v1 NAS100 M15 10Y", "lane": "backtests",
                                 "progress": 0.4, "saved": True}
    _write(repo, st)
    html = rc_client.get("/p/research/cores").text
    assert html.count("rc-b now stopped") == 2 and "rc-zzz" in html and "backtests · asleep" in html
    assert "its place saved" in html and ">asleep<" in html
    status = rc_client.get("/p/research/status").text
    assert "asleep: the tasks saved their places" in status




def test_the_webharvester_page_shows_the_agent_the_topics_and_recent_work(rc_client, repo):
    import datetime as dt
    now = dt.datetime.now(dt.timezone.utc)
    iso = lambda t: t.strftime("%Y-%m-%dT%H:%M:%SZ")
    (repo / "research" / "inbox" / "free").mkdir(parents=True)
    (repo / "research" / "topics.yaml").write_text(
        "topics:\n  - {id: gold-asia, topic: Gold in the Asian session, searches: 25}\n"
        "  - {id: oil-eia, topic: Oil after the EIA report}\n  - {id: pivots, topic: Pivot levels}\n")
    (repo / "research" / "inbox" / "free" / "pivots.md").write_text("# pivots\n")
    d = repo / "data" / "research"
    d.mkdir(parents=True)
    (d / "harvester_status.json").write_text(json.dumps({
        "at": iso(now), "running": "gold-asia", "started": iso(now - dt.timedelta(minutes=7)), "limited_until": None,
        "live": "3 searches or page reads, no file written yet; latest: Webfetch https://example.org",
        "paused": None, "waiting": ["gold-asia", "oil-eia"], "topics": {"pivots": {"status": "done", "searches": 14, "budget": 12}}}))
    (d / "harvester.json").write_text(json.dumps({
        "pivots": {"status": "collected", "at": iso(now - dt.timedelta(hours=2)), "searches": 14, "budget": 12,
                   "items": [{"kind": "FORMATION", "title": "Standard pivots hold"}, {"kind": "STRATEGY", "title": "Camarilla breakout"}]},
        "old-topic": {"status": "collected", "at": iso(now - dt.timedelta(days=3))}}))
    html = rc_client.get("/p/harvester").text
    for needle in ("WebHarvester", "WORKING", "Working on now", "gold-asia", "Gold in the Asian session", "7 min",
                   "budget about 25 searches", "oil-eia", "queued", "to review", "Standard pivots hold",
                   "14 searches of about 12", "Recent work", "reviewed", "How it's going",
                   "3 searches or page reads, no file written yet"):
        assert needle in html, needle
    assert 'href="#harvester"' in rc_client.get("/").text
    (d / "harvester_status.json").write_text(json.dumps({"at": iso(now), "running": None, "paused": "research is asleep",
                                                         "topics": {}, "waiting": []}))
    html = rc_client.get("/p/harvester").text
    assert "ASLEEP" in html and "Nothing right now" in html


def test_the_working_now_card_refreshes_from_the_runners_own_state(rc_client, repo, tmp_path, monkeypatch):
    import datetime as dt
    now = dt.datetime.now(dt.timezone.utc)
    iso = lambda t: t.strftime("%Y-%m-%dT%H:%M:%SZ")                                     # noqa: E731
    d = repo / "data" / "research"
    d.mkdir(parents=True, exist_ok=True)
    (d / "harvester_status.json").write_text(json.dumps({"at": iso(now), "running": None, "topics": {}, "waiting": []}))
    work = tmp_path / "wh"
    work.mkdir()
    monkeypatch.setenv("TRADELAB_HARVESTER", str(work))
    assert "Nothing right now" in rc_client.get("/p/harvester/now").text
    (work / "state.json").write_text(json.dumps({"running": "convert-x", "started": iso(now - dt.timedelta(minutes=3))}))
    (work / "live.json").write_text(json.dumps({"line": "2 searches or page reads, 1 file(s) written (a.yaml); latest: Bash x"}))
    html = rc_client.get("/p/harvester/now").text
    assert 'hx-trigger="every 5s [!document.hidden]"' in html and "convert-x" in html and "3 min" in html
    assert "2 searches or page reads, 1 file(s) written (a.yaml)" in html
    assert 'id="harvesterNow"' in rc_client.get("/p/harvester").text

