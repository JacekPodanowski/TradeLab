"""Repairing trade rows an older reconciler wrote wrong (I-014, T-33): planted wrong rows in the Lab's journal,
rebuilt from the broker's deals; the journal rows themselves are never edited."""
from datetime import datetime, timedelta, timezone

import pytest
from sqlalchemy import select

from tradelab.broker.base import Deal
from tradelab.execution.trading import close_figures
from tradelab.journal import Journal, read
from tradelab.journal.schema import trades as trades_table
from tradelab.sync.labdb import LabDB
from tradelab.sync.repair import apply, deal_dict, deal_from, plan, report

UTC = timezone.utc
T0 = datetime(2026, 9, 29, 21, 30, tzinfo=UTC)


def deal(pid, n, price, t, lots=0.1, closing=True, profit=0.0, commission=-0.35, swap=0.0):
    return Deal(f"d{pid}{n}", "o", pid, "EURUSD", "sell", lots, price, t, closing, profit, commission, swap)


def opening(pid, t):
    return Deal(f"d{pid}0", "o", pid, "EURUSD", "buy", 0.2, 1.1000, t, False, 0.0, -0.7, 0.0)


# the broker's truth: four positions, each opened at 1.1000 with a 20-pip stop and 10 money at risk
DEALS = {
    "p1": [opening("p1", T0), deal("p1", 1, 1.1020, T0 + timedelta(hours=1), lots=0.2, profit=40.0)],
    "p2": [opening("p2", T0), deal("p2", 1, 1.1010, T0 + timedelta(hours=1), profit=10.0),        # a partial close
           deal("p2", 2, 1.1030, T0 + timedelta(hours=2), profit=30.0)],
    "p3": [opening("p3", T0), deal("p3", 1, 1.0990, T0 + timedelta(hours=1), lots=0.2, profit=-20.0, swap=-1.5)],
    "p4": [opening("p4", T0), deal("p4", 1, 1.1040, T0 + timedelta(hours=3), lots=0.2, profit=80.0)],   # next UTC day
}


def row(pid, exit_px, exit_t, pnl, commission=-1.05):
    risk = 10.0
    return {"position_id": pid, "key": "f@v1|EURUSD|M15", "strategy": "f@v1", "symbol": "EURUSD", "tf": "M15",
            "side": "long", "lots": 0.2, "entry": 1.1000, "exit": exit_px, "initial_sl": 1.0980, "initial_tp": 1.1040,
            "sl": 1.0980, "tp": 1.1040, "open_time": T0.isoformat(), "exit_time": exit_t.isoformat(),
            "pnl": pnl, "commission": commission, "risk_money": risk, "r": round(pnl / risk, 4),
            "price_r": round((exit_px - 1.1000) / 0.0020, 4), "exit_reason": "TP"}


@pytest.fixture
def lab(tmp_path):
    db = LabDB(f"sqlite:///{(tmp_path / 'lab.db').as_posix()}")
    true = {pid: close_figures({"side": "long", "entry": 1.1000, "initial_sl": 1.0980, "risk_money": 10.0}, d)
            for pid, d in DEALS.items()}
    p1 = true["p1"]
    assert true["p3"]["swap"] == -1.5 and p1["swap"] == 0.0              # the swap kept apart too (COSTS.md, A-02)
    rows = [
        row("p1", p1["exit"], datetime.fromisoformat(p1["exit_time"]), p1["pnl"], p1["commission"]),   # right
        row("p2", 1.1030, T0 + timedelta(hours=2), 29.65),             # old bug: only the last closing deal
        row("p3", 1.0990, T0 + timedelta(hours=1), -21.05),            # the swap left out
        row("p4", 1.1040, T0 + timedelta(hours=2), 78.95),             # booked when it was seen, not when it closed
        row("p5", 1.1000, T0 + timedelta(hours=1), 0.0),               # older than the broker's deal history
    ]
    db.store("pc", "s1", [{"seq": i + 1, "time": r["exit_time"], "kind": "trade", "ref": r["position_id"], "data": r}
                          for i, r in enumerate(rows)])
    Journal(db.engine).sync()
    return db.engine, true, tmp_path


def test_the_dry_run_lists_exactly_the_planted_rows_and_write_fixes_them_once(lab):
    engine, true, data = lab
    p = plan(engine, lambda pid: DEALS.get(pid, []))
    assert p["checked"] == 5 and p["no_deals"] == ["p5"] and not p["failed"]
    got = {c["position_id"]: c["diff"] for c in p["changes"]}
    assert set(got) == {"p2", "p3", "p4"}
    assert got["p2"]["exit"] == [1.103, pytest.approx(1.102)] and got["p2"]["pnl"][1] == true["p2"]["pnl"]
    assert got["p3"]["pnl"] == [-21.05, true["p3"]["pnl"]] and "exit" not in got["p3"]
    assert set(got["p4"]) == {"exit_time"}                                # only the close time was wrong
    assert p["days"] == {"2026-09-29": -71.5, "2026-09-30": 78.95}       # p4 moves to the day it really closed
    assert "3 differ" in report(p) and "day totals that move" in report(p)

    with engine.connect() as c:
        raw_before = [dict(r) for r in c.execute(select(trades_table)).mappings().all()]
    done = apply(engine, p["changes"], data)
    assert done["written"] == 3 and list((data / "lab").glob("trade_fixes-*.jsonl"))
    t = {r["position_id"]: r for r in read.trades(engine)}
    assert t["p2"]["pnl"] == true["p2"]["pnl"] and t["p2"]["r"] == true["p2"]["r"] and t["p2"]["fixed"]
    assert t["p4"]["exit_time"] == true["p4"]["exit_time"] and "fixed" not in t["p1"]
    assert [r["position_id"] for r in read.trades(engine, since="2026-09-30")] == ["p4"]   # the real close day
    with engine.connect() as c:                                           # the journal rows are what the Trader sent
        assert [dict(r) for r in c.execute(select(trades_table)).mappings().all()] == raw_before
    again = plan(engine, lambda pid: DEALS.get(pid, []))
    assert again["changes"] == []                                         # a second run finds nothing new


def test_one_repair_at_a_time_and_a_failing_position_does_not_stop_the_rest(lab):
    engine, _, data = lab
    (data / "lab").mkdir(exist_ok=True)
    (data / "lab" / "repair.lock").write_text("123")
    with pytest.raises(RuntimeError, match="another repair"):
        apply(engine, [], data)

    def flaky(pid):
        if pid == "p2":
            raise ConnectionError("Trader unreachable")
        return DEALS.get(pid, [])
    p = plan(engine, flaky)
    assert [f["position_id"] for f in p["failed"]] == ["p2"] and {c["position_id"] for c in p["changes"]} == {"p3", "p4"}


def test_a_deal_survives_the_trip_through_the_traders_route():
    d = DEALS["p2"][1]
    assert deal_from(deal_dict(d)) == d
