"""The cTrader adapter against the fake cTrader server (local WebSocket, JSON; no internet needed)."""
import asyncio
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from tradelab.broker.base import BrokerError, NotConfigured, OrderRequest, SymbolUnavailable
from tradelab.broker.ctrader import fake_server as F
from tradelab.broker.ctrader.adapter import CTraderBroker
from tradelab.broker.ctrader.auth import TokenStore, authorize_url, code_from_redirect, exchange_code
from tradelab.broker.profiles import load_profile
from tradelab.broker.registry import open_broker

ROOT = Path(__file__).resolve().parents[2]
UTC = timezone.utc
ENV = {"CTRADER_CLIENT_ID": F.CLIENT_ID, "CTRADER_CLIENT_SECRET": F.CLIENT_SECRET, "CTRADER_ACCESS_TOKEN": F.ACCESS,
       "CTRADER_REFRESH_TOKEN": F.REFRESH, "ICMARKETS_ACCOUNT_ID": "1001", "PEPPERSTONE_ACCOUNT_ID": "2002"}


def run(scenario, env=None, broker="icmarkets", tmp=None):
    """Start a fake server, connect a broker to it, run `scenario(broker, server)`."""
    async def main():
        server = F.FakeCTraderServer()
        url = await server.start()
        profile = load_profile(broker, ROOT, {**ENV, **(env or {})})
        b = CTraderBroker(profile, tmp, url=url)
        try:
            return await scenario(b, server)
        finally:
            await b.close()
            await server.stop()
    return asyncio.run(main())


def test_connect_account_and_accounts_list(tmp_path):
    async def s(b, server):
        await b.connect()
        acc = await b.account()
        assert acc.account_id == "1001" and acc.login == "5100100" and acc.is_demo and acc.hedging
        assert acc.currency == "USD" and acc.balance == 1_000_000.0 and acc.leverage == 100.0 and acc.equity == 1_000_000.0
        accounts = await b.list_accounts()
        assert {a["account_id"] for a in accounts} == {"1001", "2002"}
        assert {a["broker"] for a in accounts} == {"IC Markets", "Pepperstone"}
    run(s, tmp=tmp_path)


def test_accounts_list_works_with_a_wrong_account_id(tmp_path, monkeypatch):
    async def main():
        server = F.FakeCTraderServer()
        monkeypatch.setenv("CTRADER_URL", await server.start())
        env = {**ENV, "ICMARKETS_ACCOUNT_ID": "9999"}
        try:
            with pytest.raises(BrokerError, match="ACCOUNT_NOT_FOUND"):
                async with open_broker("icmarkets", root=ROOT, env=env, data=tmp_path):
                    pass
            async with open_broker("icmarkets", root=ROOT, env=env, data=tmp_path, need_account=False) as b:
                return await b.list_accounts()
        finally:
            await server.stop()
    assert {a["account_id"] for a in asyncio.run(main())} == {"1001", "2002"}


def test_wrong_app_secret_is_refused(tmp_path):
    async def s(b, server):
        with pytest.raises(BrokerError) as e:
            await b.connect()
        assert e.value.code == "CH_CLIENT_AUTH_FAILURE"
    run(s, env={"CTRADER_CLIENT_SECRET": "nope"}, tmp=tmp_path)


def test_expired_token_is_refreshed_and_the_rotated_pair_saved(tmp_path):
    async def s(b, server):
        server.expire_access_next = True
        await b.connect()
        assert server.access != F.ACCESS and server.refresh != F.REFRESH       # rotated
        saved = json.loads((tmp_path / "brokers/ctrader/tokens.json").read_text())
        assert saved["access_token"] == server.access and saved["refresh_token"] == server.refresh
        assert saved["expires_at"] is not None
        # a second connection uses the saved pair, not the dead .env one
        await b.close()
        await b.connect()
        assert (await b.account()).account_id == "1001"
    run(s, tmp=tmp_path)


def test_new_env_tokens_win_over_the_saved_file(tmp_path):
    store = TokenStore(tmp_path, load_profile("icmarkets", ROOT, ENV).credentials)
    store.save("old-access", "old-refresh", 1000)
    assert store.load().access == "old-access"
    fresh = TokenStore(tmp_path, load_profile("icmarkets", ROOT, {**ENV, "CTRADER_REFRESH_TOKEN": "pasted-again"}).credentials)
    assert fresh.load().refresh == "pasted-again"


def test_symbols_mapping_and_unknown(tmp_path):
    async def s(b, server):
        info = await b.symbol("NAS100")
        assert info.name == "USTEC" and info.digits == 2 and info.lot_size == 1.0 and info.min_lots == 0.01
        fx = await b.symbol("EURUSD")
        assert fx.lot_size == 100_000 and fx.min_lots == 0.01 and fx.step_lots == 0.01 and fx.min_stop_points == 10
        assert "USTEC" in await b.broker_symbols()
        b.profile.symbols["NAS100"] = "NOPE100"
        with pytest.raises(SymbolUnavailable):
            await b.symbol("NAS100")
    run(s, tmp=tmp_path)


def test_pepperstone_uses_its_own_names_and_account(tmp_path):
    async def s(b, server):
        assert (await b.account()).account_id == "2002"
        assert (await b.symbol("NAS100")).name == "NAS100" and (await b.symbol("EU50")).name == "EUSTX50"
    run(s, broker="pepperstone", tmp=tmp_path)


def test_bars_are_decoded_closed_and_sorted(tmp_path):
    async def s(b, server):
        end = datetime(2026, 9, 25, 12, 0, tzinfo=UTC)                 # a Friday
        bars = await b.bars("EURUSD", "M15", end - timedelta(hours=10), end)
        assert len(bars) == 40
        assert all(x.time.minute % 15 == 0 for x in bars) and bars == sorted(bars, key=lambda x: x.time)
        assert all(x.low <= min(x.open, x.close) <= max(x.open, x.close) <= x.high for x in bars)
        assert abs(bars[0].close - 1.085) < 0.02
        # long M1 range: many chunks, the server's 5000-bar cap triggers hasMore paging
        m1 = await b.bars("EURUSD", "M1", end - timedelta(days=4), end)
        times = [x.time for x in m1]
        assert len(times) == len(set(times)) and times == sorted(times)
        assert len(m1) == 4 * 1440                                     # Mon 12:00 .. Fri 12:00, no weekend inside
        last = await b.last_bars("EURUSD", "H1", 30)
        assert len(last) == 30 and last[-1].time + timedelta(hours=1) <= datetime.now(UTC)
    run(s, tmp=tmp_path)


def test_stops_attached_after_the_fill_are_read_back_or_reported_missing(tmp_path, monkeypatch):
    from tradelab.broker.ctrader import adapter as A
    monkeypatch.setattr(A, "STOPS_WAIT_S", 0.5)

    async def s(b, server):
        q = await b.quote("EURUSD")
        server.stops_delay = 0.2                                        # the fill event carries no stops (I-007)
        res = await b.place(OrderRequest("EURUSD", "buy", 0.01, sl=q.ask - 0.0050, tp=q.ask + 0.0100))
        assert res.ok and res.code is None and res.sl is not None and res.tp is not None
        server.stops_delay = 60                                         # the broker never attaches them
        res = await b.place(OrderRequest("EURUSD", "buy", 0.01, sl=q.ask - 0.0050))
        assert res.ok and res.code == "STOPS_MISSING" and res.sl is None and "stop-loss" in res.message
        res = await b.place(OrderRequest("EURUSD", "buy", 0.01))       # no stops asked: no waiting, no code
        assert res.ok and res.code is None and res.latency_ms < 400
    run(s, tmp=tmp_path)


def test_market_order_modify_close_and_deals(tmp_path):
    async def s(b, server):
        q = await b.quote("EURUSD")
        assert q.ask > q.bid
        res = await b.place(OrderRequest("EURUSD", "buy", 0.01, sl=q.ask - 0.0050, tp=q.ask + 0.0100, label="tl:test"))
        assert res.ok, res
        assert res.position_id and abs(res.sl - (res.price - 0.0050)) < 1e-6 and abs(res.tp - (res.price + 0.0100)) < 1e-6
        pos = await b.positions()
        assert len(pos) == 1 and pos[0].lots == 0.01 and pos[0].label == "tl:test" and pos[0].logical == "EURUSD"
        mod = await b.modify_position(res.position_id, sl=res.price - 0.0030)
        assert mod.ok and abs(mod.sl - (res.price - 0.0030)) < 1e-6 and abs(mod.tp - res.tp) < 1e-6
        # hedging: a second position on the same symbol
        res2 = await b.place(OrderRequest("EURUSD", "sell", 0.02, sl=q.bid + 0.0050))
        assert res2.ok and len(await b.positions()) == 2
        closed = await b.close_position(res.position_id)
        assert closed.ok and len(await b.positions()) == 1
        deals = await b.deals(datetime.now(UTC) - timedelta(hours=1))
        assert [d.closing for d in deals] == [False, False, True]
        assert deals[-1].position_id == res.position_id and deals[-1].logical == "EURUSD"
    run(s, tmp=tmp_path)


def test_deals_for_position_pages_and_ignores_the_day_boundary(tmp_path):
    async def s(b, server):
        q = await b.quote("EURUSD")
        a = await b.place(OrderRequest("EURUSD", "buy", 0.01, sl=q.ask - 0.0050))
        c = await b.place(OrderRequest("EURUSD", "sell", 0.01, sl=q.bid + 0.0050))
        await b.close_position(a.position_id)
        acc = server.accounts[1001]
        # a position opened just before midnight UTC and closed just after: a daily window misses half of it
        midnight = int(datetime(2026, 9, 29, tzinfo=UTC).timestamp() * 1000)
        template = next(d for d in acc.deals if d["positionId"] == int(a.position_id))
        for dt, closing in ((-1, False), (1, True)):
            d = {**template, "dealId": next(server.ids), "positionId": 777, "executionTimestamp": midnight + dt}
            if closing:
                d["closePositionDetail"] = {"grossProfit": 1250, "moneyDigits": 2}
            acc.deals.append(d)
        server.deal_page = 1                                           # force hasMore paging
        mine = await b.deals_for_position(a.position_id)
        assert [d.closing for d in mine] == [False, True] and {d.position_id for d in mine} == {a.position_id}
        assert [d.position_id for d in await b.deals_for_position(c.position_id)] == [c.position_id]
        night = await b.deals_for_position("777")
        assert [d.closing for d in night] == [False, True] and night[1].profit == 12.5
        day = await b.deals(datetime(2026, 9, 29, tzinfo=UTC), datetime(2026, 9, 30, tzinfo=UTC))
        assert [d.closing for d in day if d.position_id == "777"] == [True]   # the window sees only the exit
    run(s, tmp=tmp_path)


def test_deals_for_a_position_held_for_weeks_in_one_week_windows(tmp_path):
    """The server refuses deal windows over a week (the real demo, 2026-09-30): an old opening is still found."""
    async def s(b, server):
        q = await b.quote("EURUSD")
        a = await b.place(OrderRequest("EURUSD", "buy", 0.01, sl=q.ask - 0.0050))
        await b.close_position(a.position_id)
        acc = server.accounts[1001]
        opening = next(d for d in acc.deals if d["positionId"] == int(a.position_id) and "closePositionDetail" not in d)
        opening["executionTimestamp"] -= 20 * 86_400_000                 # opened 20 days ago
        for d in acc.deals:
            if d["positionId"] == int(a.position_id) and "closePositionDetail" in d:
                d["executionTimestamp"] -= 10_000                       # closed 10 s ago
        server.clock_lag_ms = 1000                                     # a window ending "now" is refused
        mine = await b.deals_for_position(a.position_id)
        assert [d.closing for d in mine] == [False, True]
    run(s, tmp=tmp_path)


def test_invalid_stops_and_volume_are_rejected_without_opening(tmp_path):
    async def s(b, server):
        q = await b.quote("XAUUSD")
        wrong_side = await b.place(OrderRequest("XAUUSD", "buy", 0.01, sl=q.ask + 5))
        assert not wrong_side.ok and wrong_side.code == "TRADING_BAD_STOPS"
        too_close = await b.place(OrderRequest("XAUUSD", "buy", 0.01, sl=q.ask - 0.01))
        assert not too_close.ok and too_close.code == "TRADING_BAD_STOPS"
        tiny = await b.place(OrderRequest("XAUUSD", "buy", 0.001, sl=q.ask - 10))
        assert not tiny.ok and tiny.code == "TRADING_BAD_VOLUME"
        assert await b.positions() == []
    run(s, tmp=tmp_path)


def test_pending_order_place_and_cancel(tmp_path):
    async def s(b, server):
        q = await b.quote("EURUSD")
        res = await b.place(OrderRequest("EURUSD", "buy", 0.01, kind="limit", price=q.bid - 0.0100, sl=q.bid - 0.0150,
                                         expires=datetime.now(UTC) + timedelta(hours=2)))
        assert res.ok and res.position_id is None
        orders = await b.orders()
        assert len(orders) == 1 and orders[0].kind == "limit" and orders[0].expires is not None
        bad = await b.place(OrderRequest("EURUSD", "buy", 0.01, kind="stop", price=q.ask + 0.01, sl=q.ask + 0.02))
        assert not bad.ok and bad.code == "TRADING_BAD_STOPS"
        assert (await b.cancel_order(orders[0].order_id)).ok and await b.orders() == []
    run(s, tmp=tmp_path)


def test_market_closed_error_code(tmp_path):
    async def s(b, server):
        server.market_open = False
        q = await b.quote("EURUSD")
        res = await b.place(OrderRequest("EURUSD", "buy", 0.01, sl=q.ask - 0.005))
        assert not res.ok and res.code == "MARKET_CLOSED"
    run(s, tmp=tmp_path)


def test_reconnects_after_the_connection_drops(tmp_path):
    async def s(b, server):
        await b.connect()
        await b.client.ws.close()
        await asyncio.sleep(0.05)
        assert not b.client.connected
        assert (await b.account()).account_id == "1001"              # reconnected and re-authorised
    run(s, tmp=tmp_path)


def test_missing_keys_name_the_env_variables():
    profile = load_profile("icmarkets", ROOT, {})
    assert profile.missing() == ["CTRADER_CLIENT_ID", "CTRADER_CLIENT_SECRET", "CTRADER_ACCESS_TOKEN",
                                 "CTRADER_REFRESH_TOKEN", "ICMARKETS_ACCOUNT_ID"]
    with pytest.raises(NotConfigured, match="ICMARKETS_ACCOUNT_ID"):
        open_broker("icmarkets", root=ROOT, env={k: v for k, v in ENV.items() if k != "ICMARKETS_ACCOUNT_ID"})
    with pytest.raises(NotConfigured, match="BROKER is not set"):
        open_broker(root=ROOT, env=ENV)
    assert open_broker("pepperstone", root=ROOT, env=ENV).name == "pepperstone"


def test_per_broker_credentials_override_the_shared_ones():
    p = load_profile("pepperstone", ROOT, {**ENV, "PEPPERSTONE_CTRADER_CLIENT_ID": "other"})
    assert p.credentials.client_id == "other" and p.credentials.source == "PEPPERSTONE_CTRADER"


def test_oauth_helpers():
    url = authorize_url("abc", "http://localhost:5055/callback")
    assert "client_id=abc" in url and "scope=trading" in url
    assert code_from_redirect("http://localhost:5055/callback?code=XYZ123") == "XYZ123"
    assert code_from_redirect(" XYZ123 ") == "XYZ123"
    creds = load_profile("icmarkets", ROOT, ENV).credentials
    got = exchange_code(creds, "XYZ", "http://localhost:5055/callback",
                        fetch=lambda u: {"accessToken": "a", "refreshToken": "r", "expiresIn": 100})
    assert got["accessToken"] == "a"
    with pytest.raises(RuntimeError):
        exchange_code(creds, "XYZ", "x", fetch=lambda u: {"errorCode": "ACCESS_DENIED"})


def test_account_keeps_the_unrealised_result_per_position(tmp_path):
    async def s(b, server):
        q = await b.quote("EURUSD")
        res = await b.place(OrderRequest("EURUSD", "buy", 0.01, sl=q.ask - 0.0050, label="tl:test"))
        acc = await b.account()
        assert set(b.unrealized) == {res.position_id}                       # the Trader's /status: profit per position
        assert acc.equity == pytest.approx(acc.balance + b.unrealized[res.position_id])
    run(s, tmp=tmp_path)
