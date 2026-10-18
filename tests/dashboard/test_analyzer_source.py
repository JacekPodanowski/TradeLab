"""The panel on real data: after an analyzer run, every page and endpoint reads data/analyzer/*.json in the
documented shapes (the same SHAPES the fixtures are held to)."""
import csv
import gzip
import json
from datetime import datetime, timedelta, timezone

import pytest

from tests.unit.test_analyzer import NOW, SyntheticLab, steady

from .conftest import NUM, check_shape
from .test_api_shapes import SHAPES

UTC = timezone.utc
OPT_NUM = (*NUM, type(None))


@pytest.fixture
def analyzed(tmp_path, monkeypatch):
    """A Lab with trades on two families, one open position, an error, a gap, an Executor note, then one run."""
    monkeypatch.delenv("TRADER_URL", raising=False)
    monkeypatch.delenv("BROKER", raising=False)
    lab = SyntheticLab(tmp_path)
    now = datetime.now(UTC).replace(microsecond=0)
    steady(lab, "alpha@v1", n=40, start=now - timedelta(days=25))
    steady(lab, "beta@v1", n=40, start=now - timedelta(days=25) + timedelta(hours=3), win=1.0, every=5, symbol="XAUUSD", tf="M5")
    lab.equity(now - timedelta(days=26), 1_000_000)
    lab.equity(now - timedelta(minutes=30), 1_001_000)
    lab.add("open", now - timedelta(hours=1), {"position_id": "OPEN1", "key": "alpha@v1|EURUSD@M15", "strategy": "alpha@v1",
                                               "symbol": "EURUSD", "tf": "M15", "side": "long", "entry": 1.1, "sl": 1.099,
                                               "risk_money": 100.0, "opened_at": (now - timedelta(hours=1)).isoformat()}, "OPEN1")
    lab.event(now - timedelta(hours=3), "GAP", start=(now - timedelta(hours=3)).isoformat(), end=(now - timedelta(hours=2)).isoformat())
    lab.order(now - timedelta(hours=2), ok=False, code="10016")
    j = tmp_path / "research" / "journal"
    j.mkdir(parents=True)
    (j / f"{now:%Y-%m-%d}.md").write_text("**Seen.** A quiet day.\n\n- Pinned `alpha@v1`.\n- Watching beta.\n\n"
                                          "- 04:00 quick: no action\n- 00:07 deep: reviewed everything\n", encoding="utf-8")
    lab.run(now=now)
    return lab


def test_every_endpoint_has_the_documented_shape(analyzed, make_client):
    c = make_client(fixtures=False, repo_root=analyzed.root)
    for url, spec in SHAPES.items():
        data = c.get(url).json()
        if url == "/api/health":
            spec = {k: v for k, v in spec.items() if k != "last_publish"}      # no git in the test repo
        if url == "/api/status":
            spec = {k: v for k, v in spec.items() if k != "heartbeat_age_s"}  # no Trader configured
        if url == "/api/positions":
            spec = [{k: v for k, v in spec[0].items() if k != "open_r"}]       # open R needs the Trader's live profit
        if url == "/api/families":                                             # untraded timeframes / symbols: e null
            spec = [{**spec[0], "timeframes": [{"tf": str, "e": OPT_NUM}], "symbols": [{"symbol": str, "verdict": str,
                                                                                       "e": OPT_NUM, "n": int}]}]
        assert data, url
        check_shape(data, spec)


def test_the_numbers_are_the_analyzers(analyzed, make_client):
    c = make_client(fixtures=False, repo_root=analyzed.root)
    board = c.get("/api/leaderboard").json()
    assert [v["variant"] for v in board] == ["alpha@v1", "beta@v1"] and board[0]["e"] == 0.5 and board[0]["n"] == 40
    assert board[1]["flag"] == "RETIRE?"
    ov = c.get("/api/overview").json()
    assert ov["trades_all"] == 80 and ov["open_positions"] == 1 and ov["equity"] == 1_001_000
    assert c.get("/api/positions").json()[0]["variant"] == "alpha@v1"
    h = c.get("/api/health").json()
    assert h["gaps"][0]["duration_s"] == 3600 and h["errors"][0]["code"] == "ORD_10016"
    fams = {f["id"]: f for f in c.get("/api/families").json()}
    assert set(fams) == {"alpha", "beta"} and fams["alpha"]["versions"] == [{"v": "v1", "status": "champion"}]
    assert {s["symbol"] for s in fams["alpha"]["symbols"]} == {"EURUSD", "XAUUSD"}
    review = c.get("/api/review").json()
    assert review[0]["target"] == {"family": "beta", "version": 1} and review[0]["decision"] is None
    st = c.get("/api/status").json()
    assert st["review_open"] == 1
    assert next(x for x in st["components"] if x["name"] == "Analyzer")["state"] == "ok"
    ag = c.get("/api/agent").json()
    assert ag["note"]["markdown"].startswith("**Seen.**") and ag["last_night"]["bullets"] == ["Pinned `alpha@v1`.", "Watching beta."]
    assert [(r["kind"], r["outcome"]) for r in ag["reviews"]] == [("quick", "no action"), ("deep", "reviewed everything")]


def test_a_decision_in_the_portfolio_file_shows_at_once(analyzed, make_client):
    analyzed.portfolio({"beta": {"enabled": True, "prune": ["v1"]}})
    c = make_client(fixtures=False, repo_root=analyzed.root)
    assert c.get("/api/review").json()[0]["decision"] == "prune" and c.get("/api/status").json()["review_open"] == 0


def test_pages_render_real_data(analyzed, make_client):
    c = make_client(fixtures=False, repo_root=analyzed.root)
    for page, needles in {"overview": ["alpha", "RETIRE?", "90% CI"], "strategies": ["alpha", "beta"],
                          "trades": ["alpha", "EURUSD"], "agent": ["A quiet day", "no action"], "health": ["ORD_10016"],
                          "review": ["beta@v1"]}.items():
        html = c.get(f"/p/{page}").text
        for needle in needles:
            assert needle in html, (page, needle)
    for part in ("tiles", "flags", "positions"):
        assert c.get(f"/p/overview/{part}").status_code == 200


def _bars_cache(root, symbol, start, n):
    d = root / "data" / "bars" / "icmarkets" / symbol / "M1"
    d.mkdir(parents=True)
    rows = [[int((start + timedelta(minutes=i)).timestamp()), 1.1, 1.1005, 1.0995, 1.1002, 5] for i in range(n)]
    with gzip.open(d / f"{start:%Y-%m}.csv.gz", "wt", newline="") as f:
        w = csv.writer(f)
        w.writerow(["time", "open", "high", "low", "close", "volume"])
        w.writerows(rows)
    (d / "coverage.json").write_text(json.dumps([[start.timestamp(), (start + timedelta(minutes=n)).timestamp()]]))


def test_trade_drawer_uses_the_lab_bar_cache(tmp_path, make_client, monkeypatch):
    monkeypatch.delenv("BROKER", raising=False)
    lab = SyntheticLab(tmp_path)
    exit_t = NOW.replace(hour=10, minute=0)
    pid = lab.trade("alpha@v1", 2.0, exit_t)
    lab.run()
    c = make_client(fixtures=False, repo_root=tmp_path)
    t = c.get(f"/api/trades/{pid}").json()
    assert t["bars"] == [] and t["entry"]["price"] == 1.1 and t["tp"] == pytest.approx(1.102)   # no cache yet: prices only
    _bars_cache(tmp_path, "EURUSD", exit_t.replace(hour=0), 24 * 60)
    t = c.get(f"/api/trades/{pid}").json()
    assert len(t["bars"]) > 10 and t["entry"]["t"] in {b["t"] for b in t["bars"]} and t["exit"]["t"] in {b["t"] for b in t["bars"]}
    assert t["digits"] == 5 and t["bars_held"] == 3
    assert "Price around the trade" in c.get(f"/p/trades/{pid}").text


def test_trade_drawer_shows_no_chart_when_the_cache_ends_before_the_trade(tmp_path, make_client, monkeypatch):
    monkeypatch.delenv("BROKER", raising=False)
    lab = SyntheticLab(tmp_path)
    exit_t = NOW.replace(hour=10, minute=0)
    pid = lab.trade("alpha@v1", 2.0, exit_t)
    lab.run()
    _bars_cache(tmp_path, "EURUSD", exit_t.replace(hour=0), 9 * 60 + 20)      # ends at 09:20, inside the trade
    t = make_client(fixtures=False, repo_root=tmp_path).get(f"/api/trades/{pid}").json()
    assert t["bars"] == [] and t["exit"]["price"] == pytest.approx(1.102)


def test_before_the_first_run_the_pages_show_no_data(tmp_path, make_client, monkeypatch):
    monkeypatch.delenv("TRADER_URL", raising=False)
    c = make_client(fixtures=False, repo_root=tmp_path)
    comp = next(x for x in c.get("/api/status").json()["components"] if x["name"] == "Analyzer")
    assert comp == {"name": "Analyzer", "state": "stopped", "detail": "not run yet (tradelab analyze)"}
    assert c.get("/api/leaderboard").json() == [] and c.get("/api/families").json() == []


def test_open_r_comes_from_the_traders_profit(analyzed, make_client):
    now = datetime.now(UTC).isoformat()
    (analyzed.root / "data" / "lab").mkdir(parents=True, exist_ok=True)
    (analyzed.root / "data" / "lab" / "traders.json").write_text(json.dumps({"active": "primary", "traders": {"primary": {
        "online": True, "last_ok": now, "status": {"positions": [
            {"id": "OPEN1", "symbol": "EURUSD", "side": "buy", "lots": 1.0, "label": "tl:alpha@v1|EURUSD@M15",
             "profit": 50.0}]}}}}), encoding="utf-8")
    c = make_client(fixtures=False, repo_root=analyzed.root)
    pos = c.get("/api/positions").json()
    assert len(pos) == 1 and pos[0]["variant"] == "alpha@v1" and pos[0]["open_r"] == 0.5     # 50 / risk 100
