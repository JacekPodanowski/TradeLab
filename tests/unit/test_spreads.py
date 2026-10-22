"""The spread logger (T-136) against the fake cTrader server: its own token pair, read only, the summary."""
import asyncio
import csv
from datetime import date, datetime, timezone
from pathlib import Path

import pytest

from tradelab.broker import spreads as S
from tradelab.broker.base import NotConfigured
from tradelab.broker.ctrader import fake_server as F
from tradelab.broker.ctrader import messages as M

ROOT = Path(__file__).resolve().parents[2]
UTC = timezone.utc
ENV = {"SPREADS_CTRADER_CLIENT_ID": F.CLIENT_ID, "SPREADS_CTRADER_CLIENT_SECRET": F.CLIENT_SECRET,
       "SPREADS_CTRADER_ACCESS_TOKEN": F.ACCESS, "SPREADS_CTRADER_REFRESH_TOKEN": F.REFRESH,
       "ICMARKETS_ACCOUNT_ID": "1001", "PEPPERSTONE_ACCOUNT_ID": "2002"}
ORDER_TYPES = {M.NEW_ORDER_REQ, M.AMEND_POSITION_SLTP_REQ, M.CLOSE_POSITION_REQ, M.CANCEL_ORDER_REQ}


def logged(tmp_path, symbols, minutes=1, env=None):
    """Run the logger on the fake server for `minutes` samples; returns (server, logger)."""
    async def main():
        server = F.FakeCTraderServer()
        url = await server.start()
        brokers = {b: S.open_logger_broker(b, ROOT, {**ENV, **(env or {})}, tmp_path, url) for b in S.BROKERS}
        logger = S.SpreadLogger(brokers, symbols, tmp_path, ROOT)
        try:
            await logger.run(minutes, tmp_path / "results")
        finally:
            await server.stop()
        return server, logger
    return asyncio.run(main())


def rows(path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def test_common_symbols_are_active_and_mapped_at_both():
    got = S.common_symbols(ROOT)
    assert "XAUUSD" in got and "NAS100" in got
    assert "XMRUSD" not in got                      # unavailable at Pepperstone


def test_common_symbols_work_in_the_traders_image_without_control(tmp_path):
    import shutil
    shutil.copytree(ROOT / "config", tmp_path / "config")          # no control/symbols.yaml, as in the Trader image
    got = S.common_symbols(tmp_path)
    assert "XAUUSD" in got and "XMRUSD" not in got


def test_the_trader_pair_is_never_used():
    with pytest.raises(NotConfigured, match="own token pair"):
        S.logger_credentials("ICMARKETS", {"CTRADER_CLIENT_ID": "x", "CTRADER_REFRESH_TOKEN": "r"})
    copied = {**{k.replace("SPREADS_", ""): v for k, v in ENV.items()}, **ENV}
    with pytest.raises(NotConfigured, match="the Trader's own"):
        S.logger_credentials("ICMARKETS", copied)
    with pytest.raises(NotConfigured, match="fill in"):
        S.logger_credentials("ICMARKETS", {"SPREADS_CTRADER_CLIENT_ID": "x"})


def test_a_broker_of_its_own_pair_wins_and_keeps_its_own_token_file():
    env = {**ENV, "SPREADS_PEPPERSTONE_CTRADER_CLIENT_ID": "a", "SPREADS_PEPPERSTONE_CTRADER_CLIENT_SECRET": "b",
           "SPREADS_PEPPERSTONE_CTRADER_ACCESS_TOKEN": "c", "SPREADS_PEPPERSTONE_CTRADER_REFRESH_TOKEN": "d"}
    assert S.logger_credentials("PEPPERSTONE", env).source == "SPREADS_PEPPERSTONE_CTRADER"
    b = S.open_logger_broker("icmarkets", ROOT, ENV, Path("/nowhere"))
    assert b.store.path.name == "tokens-spreads_ctrader.json"       # never the Trader's tokens.json


def test_one_sample_from_both_brokers_read_only(tmp_path):
    server, logger = logged(tmp_path, ["EURUSD", "XAUUSD", "NAS100"])
    got = rows(tmp_path / "brokers" / "spreads" / f"{datetime.now(UTC).date().isoformat()}.csv")
    seen = {(r["broker"], r["symbol"]) for r in got}
    # the fake server has USTEC for IC Markets and NAS100 for Pepperstone: all six are watched
    assert seen == {(b, s) for b in S.BROKERS for s in ("EURUSD", "XAUUSD", "NAS100")}
    eur = next(r for r in got if r["symbol"] == "EURUSD")
    assert float(eur["spread"]) == pytest.approx(2e-5) and float(eur["ask"]) > float(eur["bid"])
    assert not ORDER_TYPES & set(server.requests)                    # it never touched an order
    assert logger.status() == {"icmarkets": "connected", "pepperstone": "connected"}


def test_swaps_in_price_units_once_a_day(tmp_path):
    logged(tmp_path, ["EURUSD", "XAUUSD"])
    got = rows(tmp_path / "brokers" / "spreads" / "swaps.csv")
    assert len(got) == 4
    eur = next(r for r in got if r["symbol"] == "EURUSD" and r["broker"] == "icmarkets")
    # the fake: swapLong -0.5 x id pips, pipPosition 4
    assert eur["unit"] == "price" and float(eur["swap_long"]) == pytest.approx(-0.5e-4)
    assert S._swap_row("d", "b", "s", {"swapCalculationType": 1, "swapLong": 2.5})["unit"] == "percent"


def test_a_symbol_one_broker_lacks_is_named_not_fatal(tmp_path):
    _, logger = logged(tmp_path, ["EURUSD", "XTIUSD"])          # the fake offers no crude oil
    assert "not watched: XTIUSD" in logger.status()["icmarkets"]
    got = rows(tmp_path / "brokers" / "spreads" / f"{datetime.now(UTC).date().isoformat()}.csv")
    assert {r["symbol"] for r in got} == {"EURUSD"}


def test_a_broker_down_leaves_the_other_logging(tmp_path):
    _, logger = logged(tmp_path, ["EURUSD"], env={"PEPPERSTONE_ACCOUNT_ID": "9999"})
    assert logger.status()["pepperstone"].startswith("NOT connected")
    got = rows(tmp_path / "brokers" / "spreads" / f"{datetime.now(UTC).date().isoformat()}.csv")
    assert {r["broker"] for r in got} == {"icmarkets"}
    assert "pepperstone: NOT connected" in (tmp_path / "results" / "SPREADS.md").read_text(encoding="utf-8")


def sample(t, broker, symbol, spread):
    return {"time": t, "broker": broker, "symbol": symbol, "spread": spread}


def test_summary_by_new_york_hour_across_the_clock_change():
    # 21:30 UTC is 17:30 in New York in October (EDT) and 16:30 in November (EST)
    got = S.summarize([sample("2026-10-20T21:30:00Z", "icmarkets", "EURUSD", 1.0),
                       sample("2026-11-03T22:30:00Z", "icmarkets", "EURUSD", 3.0),
                       sample("2026-11-03T21:30:00Z", "icmarkets", "EURUSD", 0.5)])
    by_hour = {r["hour_ny"]: r for r in got}
    assert by_hour[17]["samples"] == 2 and float(by_hour[17]["median"]) == 2.0
    assert by_hour[16]["samples"] == 1
    assert by_hour["all"]["samples"] == 3 and by_hour["all"]["days"] == 2 and float(by_hour["all"]["p90"]) == 3.0


def test_compare_leaves_the_rollover_out_of_the_good_hours():
    from tradelab.execution.costs import Costs
    xs = [sample("2026-10-20T14:00:00Z", "icmarkets", "EURUSD", 0.00002),
          sample("2026-10-20T21:10:00Z", "icmarkets", "EURUSD", 0.0002)]      # 17:10 New York: the rollover
    row = S.compare(xs, {"EURUSD": Costs("EURUSD", 0.00002, 0, 0)})[0]
    assert row["icmarkets"]["good"] == pytest.approx(0.00002) and row["icmarkets"]["all"] == pytest.approx(0.00011)
    assert row["pepperstone"] is None
    md = S.render([row], None, 14, datetime(2026, 10, 21, tzinfo=UTC))
    assert "| EURUSD | 2e-05 | 2e-05 |" in md and "| 1.00 |" in md


def test_stale_quotes_and_cut_lines_are_left_out(tmp_path):
    p = tmp_path / "2026-10-20.csv"
    p.write_text("time,broker,symbol,bid,ask,spread,age_s\n"
                 "2026-10-20T14:00:00Z,icmarkets,EURUSD,1,1.00002,0.00002,3\n"
                 "2026-10-20T14:01:00Z,icmarkets,EURUSD,1,1.0001,0.0001,900\n"
                 "2026-10-20T14:02:00Z,icmarkets,EUR", encoding="utf-8")
    got = S.read_samples(tmp_path, 14, date(2026, 10, 21))
    assert [r["spread"] for r in got] == [0.00002]
    assert S.read_samples(tmp_path, 1, date(2026, 10, 21)) == []     # outside the window
