"""The Lab's journal: raw Trader rows -> typed tables, once; the reader; the traded-versions hash registry."""
from pathlib import Path

from tradelab.journal import Journal, read
from tradelab.sync.lab import Lab
from tradelab.sync.labdb import LabDB

ROOT = Path(__file__).resolve().parents[2]
TRADE = {"position_id": "77", "key": "london_breakout@v1|EURUSD@M15", "strategy": "london_breakout@v1", "symbol": "EURUSD",
         "tf": "M15", "side": "long", "lots": 1.0, "entry": 1.1, "exit": 1.101, "initial_sl": 1.099, "initial_tp": 1.102,
         "open_time": "2026-10-01T08:00:00+00:00", "exit_time": "2026-10-01T09:00:00+00:00", "pnl": 93.0,
         "risk_money": 100.0, "r": 0.93, "price_r": 1.0, "exit_reason": "TRAIL", "spread_entry": 0.00002,
         "slippage": 0.0, "context": {"adx": 31.0}, "commission": -7.0}


def raw(seq, kind, data, time="2026-10-01T09:00:00+00:00", ref=None):
    return {"seq": seq, "time": time, "kind": kind, "ref": ref, "data": data}


def loaded(sha, seq, time="2026-10-01T07:00:00+00:00"):
    return raw(seq, "event", {"code": "TRADING_LOADED", "tracks": 1, "versions": {"london_breakout@v1": sha}}, time)


def db(tmp_path) -> LabDB:
    return LabDB(f"sqlite:///{(tmp_path / 'lab.db').as_posix()}")


def test_rows_become_typed_tables_once(tmp_path):
    d = db(tmp_path)
    d.store("pc", "s1", [
        loaded("a" * 64, 1),
        raw(2, "decision", {"key": TRADE["key"], "strategy": "london_breakout@v1", "symbol": "EURUSD", "tf": "M15",
                            "side": "long", "bar_time": "2026-10-01T08:00:00+00:00", "outcome": "OPENED",
                            "position_id": "77", "stages": {}, "context": {"adx": 31.0}}, ref="77"),
        raw(3, "order", {"key": TRADE["key"], "symbol": "EURUSD", "side": "long", "lots": 1.0, "ok": True, "code": None,
                         "latency_ms": 120.0, "price": 1.1, "slippage": 0.0}, ref="77"),
        raw(4, "open", {"position_id": "77", "key": TRADE["key"], "entry": 1.1, "sl": 1.099, "risk_money": 100.0}, ref="77"),
        raw(5, "trade", TRADE, ref="77"),
        raw(6, "equity", {"balance": 1_000_093.0, "equity": 1_000_093.0, "positions": 0, "currency": "USD"}),
        raw(7, "deal", {"deal_id": "9"}),
    ])
    j = Journal(d.engine)
    assert j.sync()["rows"] == 7
    assert j.sync()["rows"] == 0                                        # nothing twice
    (t,) = read.trades(d.engine)
    assert t["r"] == 0.93 and t["exit_reason"] == "TRAIL" and t["context"] == {"adx": 31.0}
    assert t["commission"] == -7.0 and t["node"] == "pc"                 # a field without a column comes from data
    assert read.decisions(d.engine, outcome="OPENED")[0]["position_id"] == "77"
    assert read.orders(d.engine)[0]["latency_ms"] == 120.0 and read.opens(d.engine)[0]["risk_money"] == 100.0
    assert read.equity(d.engine)[0]["balance"] == 1_000_093.0
    assert [e["code"] for e in read.events(d.engine)] == ["TRADING_LOADED"]
    assert read.trades(d.engine, since="2026-10-02") == [] and read.trades(d.engine, strategy="x@v1") == []
    d.store("pc", "s1", [raw(8, "trade", {**TRADE, "position_id": "78", "exit_time": "2026-10-02T09:00:00+00:00"})])
    assert j.sync()["rows"] == 1 and len(read.trades(d.engine)) == 2


def test_a_traded_version_whose_file_changed_is_flagged(tmp_path):
    d = db(tmp_path)
    j = Journal(d.engine)
    d.store("pc", "s1", [loaded("a" * 64, 1)])
    assert j.sync()["new_versions"] == ["london_breakout@v1"]
    d.store("pc", "s1", [loaded("a" * 64, 2), loaded("b" * 64, 3)])              # changed before any trade: noted, fine
    got = j.sync()
    assert got["hash_changed"][0]["traded"] == 0
    d.store("pc", "s1", [raw(4, "trade", TRADE, ref="77"), loaded("c" * 64, 5)])
    got = j.sync()
    assert got["hash_changed"][0]["traded"] == 1 and got["hash_changed"][0]["sha256"] == "c" * 64
    assert {v["sha256"][0] for v in read.variants(d.engine)} == {"a", "b", "c"}


def test_the_lab_alerts_e_hash_changed_after_a_pull(tmp_path):
    d = db(tmp_path)
    lab = Lab(root=ROOT, data=tmp_path / "lab", env={}, db=d)
    d.store("pc", "s1", [loaded("a" * 64, 1), raw(2, "trade", TRADE, ref="77"), loaded("b" * 64, 3)])
    got = lab.import_journal()
    assert got["rows"] == 3 and got["hash_changed"] == 1
    assert [a["code"] for a in lab.alerts()] == ["E_HASH_CHANGED"]
