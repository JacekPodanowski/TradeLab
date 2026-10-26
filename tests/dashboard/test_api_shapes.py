"""Every /api endpoint returns the documented shape (docs/FRONTEND.md §6), so the analyzer can later fill the same one."""
import re

import pytest

from .conftest import NUM, OPT_STR, check_shape

ISO_TS = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

ADJUSTED_FOR = (dict, type(None))
TRADE = {"id": str, "closed_at": str, "variant": str, "symbol": str, "timeframe": str, "side": str, "r": NUM,
         "exit_reason": str, "bars": int, "context": dict}

SHAPES = {
    "/api/status": {"state": str, "mode": str, "heartbeat_age_s": NUM, "review_open": int,
                    "components": [{"name": str, "state": str, "detail": str}]},
    "/api/overview": {"equity": NUM, "start_equity": NUM, "cum_r": NUM, "today_r": NUM, "today_trades": int, "r_5d": NUM,
                      "e_all": NUM, "trades_all": int, "win_rate": NUM, "open_risk_pct": NUM, "open_risk_usd": NUM,
                      "open_positions": int, "updated_at": str},
    "/api/equity?range=60": [{"date": str, "day_r": NUM, "cum_r": NUM, "equity": NUM}],
    "/api/daily?days=30": [{"date": str, "r": NUM, "pnl": NUM}],
    "/api/leaderboard": [{"variant": str, "family": str, "version": int, "scope": str, "adjusted_for": ADJUSTED_FOR,
                          "status": str, "n": int, "win_rate": NUM, "e": NUM, "ci_lo": NUM, "ci_hi": NUM, "pf": NUM,
                          "max_dd_r": NUM, "e30": NUM, "spark": [NUM], "timeframes": [{"tf": str, "e": NUM, "n": int}],
                          "flag": OPT_STR}],
    "/api/fit": {"symbols": [str], "rows": [{"family": str, "scope": str, "cells": dict}]},
    "/api/flags": [{"code": str, "item": str, "detail": str, "severity": str}],
    "/api/positions": [{"variant": str, "symbol": str, "timeframe": str, "side": str, "opened_at": str, "open_r": NUM}],
    "/api/families": [{"id": str, "scope": str, "adjusted_for": ADJUSTED_FOR, "base": OPT_STR, "description": str,
                       "versions": [{"v": str, "status": str}], "timeframes": [{"tf": str, "e": NUM}],
                       "symbols": [{"symbol": str, "verdict": str, "e": NUM, "n": int}], "cap_used": int, "cap_max": int}],
    "/api/trades": [TRADE],
    "/api/agent": {"note": {"date": str, "markdown": str}, "reviews": [{"time": str, "kind": str, "outcome": str}],
                   "experiments": [{"status": str, "id": str, "text": str}],
                   "evolution": [{"date": str, "event": str, "detail": str}]},
    "/api/health": {"uptime_pct": NUM, "gaps": [{"start": str, "duration_s": NUM, "positions": int, "handled": str}],
                    "reconnects": int, "orders_ok": int, "orders_rejected": int, "last_publish": {"at": str, "commit": str},
                    "errors": [{"code": str, "count": int, "last": str, "example": str}]},
    "/api/review": [{"id": str, "title": str, "reason": str, "recommended": str, "decision": OPT_STR}],
}


@pytest.mark.parametrize("url", SHAPES)
def test_endpoint_shape(client, url):
    res = client.get(url)
    assert res.status_code == 200, res.text
    data = res.json()
    assert data, f"{url} fixture is empty"
    check_shape(data, SHAPES[url])


def test_trade_detail_shape(client):
    trade_id = client.get("/api/trades?limit=1").json()[0]["id"]
    t = client.get(f"/api/trades/{trade_id}").json()
    check_shape(t, {**{k: v for k, v in TRADE.items() if k != "bars"},
                    "bars": [{"t": str, "o": NUM, "h": NUM, "l": NUM, "c": NUM}],
                    "entry": {"t": str, "price": NUM}, "exit": {"t": str, "price": NUM}, "sl": NUM, "tp": NUM})
    assert t["id"] == trade_id
    bars = t["bars"]
    assert all(b["l"] <= min(b["o"], b["c"]) and b["h"] >= max(b["o"], b["c"]) for b in bars)
    assert t["entry"]["t"] in {b["t"] for b in bars} and t["exit"]["t"] in {b["t"] for b in bars}
    long = t["side"] == "long"
    assert (t["sl"] < t["entry"]["price"] < t["tp"]) if long else (t["tp"] < t["entry"]["price"] < t["sl"])


def test_unknown_trade_is_404(client):
    assert client.get("/api/trades/nope").status_code == 404


def test_values_follow_the_contract(client):
    """UTC ISO timestamps; R values rounded to 2 decimals; enums from the spec."""
    status = client.get("/api/status").json()
    assert status["state"] in {"running", "degraded", "stopped"} and status["mode"] in {"demo", "live"}
    assert ISO_TS.match(client.get("/api/overview").json()["updated_at"])
    for row in client.get("/api/equity?range=all").json():
        assert ISO_DATE.match(row["date"]) and row["day_r"] == round(row["day_r"], 2)
    for v in client.get("/api/leaderboard").json():
        assert v["status"] in {"champion", "challenger", "retired"} and v["scope"] in {"general", "adjusted"}
        assert v["ci_lo"] <= v["e"] <= v["ci_hi"] and len(v["spark"]) == 30
        assert all(x == round(x, 2) for x in (v["e"], v["ci_lo"], v["ci_hi"], v["e30"]))
    for t in client.get("/api/trades?limit=1000").json():
        assert ISO_TS.match(t["closed_at"]) and t["side"] in {"long", "short"} and t["r"] == round(t["r"], 2)
    for p in client.get("/api/positions").json():
        assert ISO_TS.match(p["opened_at"]) and p["side"] in {"long", "short"}
    fit = client.get("/api/fit").json()
    for row in fit["rows"]:
        for sym, cell in row["cells"].items():
            assert sym in fit["symbols"] and cell["verdict"] in {"FAV", "AVOID", "OPEN"}
            check_shape(cell, {"e": NUM, "n": int, "verdict": str, "by_tf": dict})
            assert sum(x["n"] for x in cell["by_tf"].values()) == cell["n"]
    for it in client.get("/api/review").json():
        assert it["recommended"] in {"keep", "pin", "prune"}


def test_leaderboard_is_sorted_by_expectancy(client):
    es = [v["e"] for v in client.get("/api/leaderboard").json()]
    assert es == sorted(es, reverse=True)


@pytest.mark.parametrize("rng, n", [("30", 30), ("60", 60), ("all", 120)])
def test_equity_ranges(client, rng, n):
    assert len(client.get(f"/api/equity?range={rng}").json()) == n


def test_equity_rejects_unknown_range(client):
    assert client.get("/api/equity?range=7").status_code == 422


def test_trade_filters(client):
    all_trades = client.get("/api/trades?limit=1000").json()
    assert len(client.get("/api/trades?limit=5").json()) == 5
    closed = [t["closed_at"] for t in all_trades]
    assert closed == sorted(closed, reverse=True)
    for key, field in (("variant", "variant"), ("symbol", "symbol"), ("tf", "timeframe"), ("side", "side"), ("exit", "exit_reason")):
        value = all_trades[3][field]
        got = client.get("/api/trades", params={key: value, "limit": 1000}).json()
        assert got and all(t[field] == value for t in got)
    got = client.get("/api/trades", params={"from": "2026-09-27", "to": "2026-09-27", "limit": 1000}).json()
    assert got and all(t["closed_at"].startswith("2026-09-27") for t in got)


def test_without_fixtures_every_page_shows_its_layout_with_no_data(make_client, monkeypatch):
    monkeypatch.delenv("TRADER_URL", raising=False)
    c = make_client(fixtures=False)
    assert c.get("/api/overview").json()["equity"] is None and c.get("/api/leaderboard").json() == []
    for page, needles in {"overview": ["Account equity", "Leaderboard", "<th>Variant</th>", 'class="empty-row"', "No data"],
                          "strategies": ["No data"], "trades": ["<th>Closed (UTC)</th>", "No data"],
                          "agent": ["Daily note", "No data"], "health": ["Uptime", "<th>Start (UTC)</th>", "No data"],
                          "review": ["No data"]}.items():
        html = c.get(f"/p/{page}").text
        for needle in needles:
            assert needle in html, (page, needle)
    for part in ("tiles", "flags", "positions"):
        assert c.get(f"/p/overview/{part}").status_code == 200
    st = c.get("/api/status").json()
    assert st["state"] == "stopped" and st["components"][0] == {"name": "Trader", "state": "down", "detail": "TRADER_URL not set"}
    assert "sample data" not in c.get("/").text


def test_real_status_comes_from_the_lab(make_client, monkeypatch, tmp_path):
    import json
    from datetime import datetime, timezone
    monkeypatch.setenv("TRADER_URL", "http://127.0.0.1:9")
    monkeypatch.setenv("TRADER_TOKEN", "x" * 20)
    now = datetime.now(timezone.utc).isoformat()
    status = {"node": "pc", "mode": "trading", "heartbeat_age_s": 3.0, "broker": {"name": "icmarkets", "connected": True, "latency_ms": 20.0},
              "account": {"demo": True}, "bundle": {"applied": {"sha256": "ab" * 32}}, "journal": {"uncollected": 4}, "flags": []}
    (tmp_path / "data/lab").mkdir(parents=True)
    (tmp_path / "data/lab/traders.json").write_text(json.dumps(
        {"active": "primary", "traders": {"primary": {"online": True, "last_ok": now, "status": status}}}))
    st = make_client(fixtures=False).get("/api/status").json()
    assert st["state"] == "running" and st["mode"] == "demo" and st["heartbeat_age_s"] >= 3
    assert [c["name"] for c in st["components"]][:3] == ["Trader", "Broker", "Not collected"]
    status["broker"] = {"name": "icmarkets", "connected": False, "error": "fill in .env"}
    (tmp_path / "data/lab/traders.json").write_text(json.dumps(
        {"active": "primary", "traders": {"primary": {"online": True, "last_ok": now, "status": status}}}))
    assert make_client(fixtures=False).get("/api/status").json()["state"] == "degraded"


def test_the_leaderboard_hides_retired_versions_and_archived_families(tmp_path):
    import json as _json
    from tradelab.dashboard.api import AnalyzerSource
    (tmp_path / "data" / "analyzer").mkdir(parents=True)
    (tmp_path / "strategies" / "archive" / "gone").mkdir(parents=True)
    rows = [{"variant": "orb@v1", "e": 0.1, "status": "champion"}, {"variant": "orb@v2", "e": 0.3, "status": "retired"},
            {"variant": "gone@v1", "e": 0.2, "status": "champion"}]
    (tmp_path / "data" / "analyzer" / "leaderboard.json").write_text(_json.dumps(rows), encoding="utf-8")
    assert [v["variant"] for v in AnalyzerSource(tmp_path).leaderboard()] == ["orb@v1"]
    (tmp_path / "data" / "analyzer" / "families.json").write_text(_json.dumps([{"id": "orb"}, {"id": "gone"}]))
    assert [f["id"] for f in AnalyzerSource(tmp_path).families()] == ["orb"]     # the Strategies page too
    (tmp_path / "strategies" / "fresh").mkdir()                    # new today: the analyzer hasn't listed it yet
    (tmp_path / "strategies" / "fresh" / "v1.tsf.yaml").write_text(
        "meta: {id: fresh, version: 1, description: '[GENERAL] Works on: XAUUSD.'}\n"
        "market: {symbols: [XAUUSD], timeframes: [H1]}\n", encoding="utf-8")
    (tmp_path / "control").mkdir()
    (tmp_path / "control" / "portfolio.yaml").write_text("families:\n  fresh: {enabled: true}\n", encoding="utf-8")
    fams = AnalyzerSource(tmp_path).families()
    assert [f["id"] for f in fams] == ["orb", "fresh"]
    assert fams[1]["versions"] == [{"v": "v1", "status": "champion"}] and fams[1]["symbols"][0]["symbol"] == "XAUUSD"


def test_the_managers_review_is_parsed_for_the_overview(tmp_path):
    from tradelab.dashboard.api import manager_review
    (tmp_path / "research").mkdir()
    assert manager_review(tmp_path) is None
    (tmp_path / "research" / "review.md").write_text(
        "---\nat: 2026-10-05 18:07 UTC\nlab: online\n---\n# Two archived, one new to test\n\n"
        "One. **Two** is bold. Three. Four.\nFive. Six is cut.\n", encoding="utf-8")
    r = manager_review(tmp_path)
    assert r["at"] == "2026-10-05 18:07 UTC" and r["lab"] == "online" and r["title"] == "Two archived, one new to test"
    assert r["summary"] == "One. **Two** is bold. Three. Four. Five."                 # at most 5 sentences
    assert r["sentences"] == ["One.", "**Two** is bold.", "Three.", "Four.", "Five."]    # one a line on the panel


def test_a_new_strategy_reaches_the_open_strategies_page_on_its_next_refresh(make_client, tmp_path):
    (tmp_path / "control").mkdir()
    (tmp_path / "control" / "portfolio.yaml").write_text("families: {}\n", encoding="utf-8")
    c = make_client(fixtures=False)
    first = c.get("/p/strategies")
    h = first.headers["X-Live-Hash"]
    assert c.get("/p/strategies", headers={"X-Live-Hash": h}).status_code == 204       # nothing new: no reload
    (tmp_path / "strategies" / "fresh").mkdir(parents=True)                           # a strategy added to the code
    (tmp_path / "strategies" / "fresh" / "v1.tsf.yaml").write_text(
        "meta: {id: fresh, version: 1, description: '[GENERAL] Works on: XAUUSD.'}\n"
        "market: {symbols: [XAUUSD], timeframes: [H1]}\n", encoding="utf-8")
    again = c.get("/p/strategies", headers={"X-Live-Hash": h})
    assert again.status_code == 200 and "fresh" in again.text and "fresh" not in first.text


def test_each_version_carries_its_own_status_and_results_for_the_version_switch():
    from tradelab.dashboard.api import strategy_rows
    fams = [{"id": "st", "versions": [{"v": "v1", "status": "retired"}, {"v": "v2", "status": "champion"}]}]
    board = [{"variant": "st@v1", "family": "st", "n": 10, "e": 0.2}, {"variant": "st@v2", "family": "st", "n": 4, "e": -0.1}]
    bt = {"st@v1": {"3Y": {"r": 5.0, "trades": 100}}, "st@v2": {"3Y": {"r": 9.0, "trades": 120}}}
    row = strategy_rows(fams, board, bt, {"st": True}, {"st": {"v2"}})[0]          # v1 pruned: v2 trades
    v1, v2 = row["version_rows"]
    assert (v1["state"], v2["state"]) == ("not traded", "trading") and v1["replaced"] and not v2["replaced"]
    assert v1["live"]["n"] == 10 and v2["bt"]["3Y"]["r"] == 9.0
    off = strategy_rows(fams, board, bt, {"st": False})[0]["version_rows"][0]
    assert off["state"] == "backtest only" and not off["replaced"]          # a backtest-only family is not crossed out


def test_versions_carry_their_6_month_check():
    from tradelab.dashboard.api import strategy_rows
    fams = [{"id": "st", "versions": [{"v": "v1", "status": "retired"}, {"v": "v2", "status": "champion"}]}]
    gate = {"st@v2": {"ho_at": "2026-10-27", "ho_r": 4.5, "ho_n": 31, "ho_verdict": "pass"}}
    row = strategy_rows(fams, [], {}, {"st": True}, None, gate)[0]
    v1, v2 = row["version_rows"]
    assert v1["ho"] is None and v2["ho"] == {"r": 4.5, "n": 31, "verdict": "pass", "at": "2026-10-27"}
    assert row["ho"] == v2["ho"]                                  # the row shows the version it shows
