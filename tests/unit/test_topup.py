"""T-07: the hourly top-up of the bar cache (through the Trader: one broker token pair, the Trader's), the
stale-data alert, and the research worker's rotation (backfill, jobs, evolver, Formationer)."""
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
import yaml

from tradelab.broker.base import Bar
from tradelab.market.bar_cache import BarCache, TraderBarSource
from tradelab.research import topup
from tradelab.research.backfill import Backfill
from tradelab.research.worker import ROTATION, ResearchWorker, make_cache_factory, read_status

ROOT = Path(__file__).resolve().parents[2]
UTC = timezone.utc
BROKER_PAIR = {"CTRADER_CLIENT_ID": "app", "CTRADER_CLIENT_SECRET": "secret", "CTRADER_ACCESS_TOKEN": "access",
               "CTRADER_REFRESH_TOKEN": "refresh", "ICMARKETS_ACCOUNT_ID": "1001", "BROKER": "icmarkets"}
WED = datetime(2026, 9, 23, 15, 0, tzinfo=UTC)             # a Wednesday afternoon: every market open
SAT = datetime(2026, 9, 26, 15, 0, tzinfo=UTC)


# ---------------- the bar source: only the Trader ----------------
def test_the_lab_gets_its_bars_through_the_trader_and_never_logs_in_itself(tmp_path):
    """One token pair per app, and the Trader holds it: even with the pair in the environment, the Lab has no
    bar source without a Trader, and with one every bar comes through its GET /bars."""
    assert make_cache_factory(ROOT, tmp_path / "data", BROKER_PAIR)() is None
    cache = make_cache_factory(ROOT, tmp_path / "data",
                               {**BROKER_PAIR, "TRADER_URL": "http://127.0.0.1:9", "TRADER_TOKEN": "t"})()
    assert isinstance(cache.source, TraderBarSource) and cache.source.name == "icmarkets"
    assert not (tmp_path / "data" / "brokers").exists()                     # no token file: no broker login


# ---------------- the top-up ----------------
class Minutes:
    """A broker that has every minute of the week (none at the weekend); counts the requests."""
    name = "fake"

    def __init__(self, fail=()):
        self.calls, self.fail = [], set(fail)

    def fetch(self, symbol, tf, start, end):
        self.calls.append((symbol, start, end))
        if symbol in self.fail:
            raise OSError("broker says no")
        out, t = [], start
        while t < end:
            if topup.market_open(symbol, t):
                out.append(Bar(t, 1.0, 1.1, 0.9, 1.0, 1))
            t += timedelta(minutes=1)
        return out


def mini_root(tmp_path, symbols=("EURUSD", "BTCUSD", "XAUUSD")):
    root = tmp_path / "repo"
    (root / "control").mkdir(parents=True, exist_ok=True)
    (root / "control/symbols.yaml").write_text(yaml.safe_dump({"active": list(symbols)}))
    (root / "control/research.yaml").write_text('timezone: UTC\ndefault: "on"\n')
    return root


def test_the_top_up_fetches_only_the_missing_minutes_up_to_now(tmp_path):
    root, data = mini_root(tmp_path), tmp_path / "data"
    src = Minutes()
    cache = BarCache(data / "bars", src)
    now = datetime.now(UTC).replace(second=0, microsecond=0)
    cache.ensure("EURUSD", "M1", now - timedelta(hours=6), now - timedelta(hours=3))
    cache.ensure("XAUUSD", "M1", now - timedelta(hours=6), now - timedelta(hours=3))
    src.calls.clear()
    src.fail = {"XAUUSD"}
    res = topup.run(root, data, cache, now)
    assert res["BTCUSD"]["error"].startswith("no history yet")              # the bulk download's job, not ours
    assert res["XAUUSD"]["error"] == "OSError: broker says no"               # one symbol fails, the rest go on
    assert [c[0] for c in src.calls] == ["EURUSD", "XAUUSD"]
    assert src.calls[0][1] == now - timedelta(hours=3)                        # from the end of the cache ...
    assert datetime.fromisoformat(res["EURUSD"]["until"]) >= now - topup.MARGIN - timedelta(minutes=1)   # ... to now
    assert not topup.due(data, now) and topup.due(data, now + topup.EVERY)
    src.fail = {"EURUSD", "XAUUSD"}
    topup.run(root, data, cache, now + topup.EVERY)                               # every symbol failed ...
    assert not topup.due(data, now + topup.EVERY) and topup.due(data, now + topup.EVERY + topup.RETRY)   # ... retry soon
    src.fail = {"XAUUSD"}
    src.calls.clear()
    topup.run(root, data, cache, now)
    assert [c[0] for c in src.calls] == ["XAUUSD"]
    with topup._Lock(data):                                                   # one top-up at a time
        with pytest.raises(topup.Busy):
            topup.run(root, data, cache, now)
    assert not (data / "research" / "topup.lock").exists()                           # nothing missing: no request


# ---------------- the stale-data alert ----------------
def write_cov(data, sym, end):
    d = data / "bars" / "fake" / sym / "M1"
    d.mkdir(parents=True, exist_ok=True)
    (d / "coverage.json").write_text(json.dumps([[end.timestamp() - 86400, end.timestamp()]]))


ENV = {"BROKER": "fake"}


def alerts(data):
    p = data / "lab" / "alerts.jsonl"
    return [json.loads(x) for x in p.read_text().splitlines()] if p.exists() else []


def test_a_stale_cache_on_a_trading_day_is_an_alert_once_and_clears(tmp_path):
    root, data = mini_root(tmp_path, ("EURUSD", "BTCUSD")), tmp_path / "data"
    write_cov(data, "EURUSD", WED - timedelta(hours=3))
    write_cov(data, "BTCUSD", WED - timedelta(minutes=30))
    fr = topup.check(root, data, WED, ENV)
    assert fr["EURUSD"]["stale"] and not fr["BTCUSD"]["stale"]
    assert [a["code"] for a in alerts(data)] == ["BARS_STALE"] and "EURUSD" in alerts(data)[0]["message"]
    topup.check(root, data, WED + timedelta(minutes=5), ENV)
    assert len(alerts(data)) == 1                                             # once, not every check
    assert topup.read_state(data)["stale"] == {"EURUSD": WED.isoformat(timespec="seconds")}
    write_cov(data, "EURUSD", WED)
    topup.check(root, data, WED + timedelta(minutes=10), ENV)
    assert [a["code"] for a in alerts(data)] == ["BARS_STALE", "BARS_CURRENT"] and not topup.read_state(data)["stale"]


def test_the_weekend_is_not_stale_but_crypto_trades_on():
    assert not topup.stale("EURUSD", SAT - timedelta(days=1), SAT)
    assert topup.stale("BTCUSD", SAT - timedelta(hours=3), SAT)
    sun_open = datetime(2026, 9, 27, 21, 30, tzinfo=UTC)                     # 17:30 New York: open 30 min
    assert not topup.stale("EURUSD", datetime(2026, 9, 25, 21, 0, tzinfo=UTC), sun_open)
    assert topup.stale("EURUSD", datetime(2026, 9, 25, 21, 0, tzinfo=UTC), sun_open + timedelta(hours=2))
    assert topup.market_open("XAUUSD", WED) and not topup.market_open("XAUUSD", SAT)


# ---------------- the worker ----------------
class NoWork(Backfill):
    def queue(self, now, cells=None):
        return []


def test_the_worker_tops_up_even_when_research_is_off(tmp_path):
    root, data = mini_root(tmp_path, ("EURUSD",)), tmp_path / "data"
    (root / "control/research.yaml").write_text('timezone: UTC\ndefault: "off"\n')
    src = Minutes()
    cache = BarCache(data / "bars", src)
    now = datetime.now(UTC).replace(second=0, microsecond=0)
    cache.ensure("EURUSD", "M1", now - timedelta(hours=5), now - timedelta(hours=4))
    w = ResearchWorker(root, data, NoWork(root, data, lambda: cache, None), commit=False)
    st = w.tick(now)
    w.topup_thread.join(10)
    assert st["state"] == "off" and topup.read_state(data)["symbols"]["EURUSD"]["added"] > 0
    assert w.tick(now + timedelta(minutes=1))["topup"]["last_run"]
    assert w.topup_thread.is_alive() is False and len(src.calls) == 2         # not again within the hour


def test_the_worker_takes_the_kinds_in_turn_and_skips_what_has_nothing_to_do(tmp_path, monkeypatch):
    root, data = mini_root(tmp_path), tmp_path / "data"
    w = ResearchWorker(root, data, NoWork(root, data, None, None), commit=False, topup_on=False)
    ran = []

    def fake_plan(kind, now):
        if kind in w.backoff and now < w.backoff[kind]:
            return None
        if kind in ("jobs", "calibrate", "datacheck"):        # no job waiting, the weekly ones not due
            return None
        return kind, kind, (lambda: ran.append(kind) or (None if kind == "evolver" else "did"))
    monkeypatch.setattr(w, "_plan", fake_plan)
    now = WED
    for _ in range(5):
        w.tick(now)
        w.thread.join(5)
        now += timedelta(seconds=30)
    assert ran == ["backfill", "evolver", "formations", "backfill", "formations"]   # evolver backed off after None
    assert ROTATION == ("backfill", "jobs", "evolver", "formations", "calibrate", "datacheck")
    assert read_status(data)["last_result"]["kind"] == "formations"


def test_missing_evolver_and_formationer_are_skipped(tmp_path, monkeypatch):
    import tradelab.research.worker as W
    root, data = mini_root(tmp_path), tmp_path / "data"
    w = ResearchWorker(root, data, NoWork(root, data, None, None), commit=False, topup_on=False)
    monkeypatch.setattr(W, "_optional", lambda name: None)
    (data / "evidence").mkdir(parents=True, exist_ok=True)                  # the calibrator ran today: not due
    (data / "evidence" / "calibrate.json").write_text(json.dumps({"last_run": WED.isoformat()}))
    st = w.tick(WED)
    assert st["current_job"] is None and st["idle_reason"].startswith("nothing to do")
    assert W._optional.__name__ == "<lambda>"
    monkeypatch.undo()
    assert W._optional("tradelab.no_such_module_t07") is None
