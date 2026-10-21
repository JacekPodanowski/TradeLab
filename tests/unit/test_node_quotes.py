"""The Trader's switchable live quotes (node/quotes.py) and the spread logger reading them (broker/spreads.py)."""
import asyncio
from datetime import datetime, timezone
from types import SimpleNamespace

from tradelab.broker import spreads as S
from tradelab.broker.base import Quote
from tradelab.node.quotes import QuoteService

UTC = timezone.utc


class Store(dict):
    def get(self, k, default=None):
        return super().get(k, default)

    def set(self, k, v):
        self[k] = v


class Fake:
    def __init__(self, name):
        self.name, self.client = name, SimpleNamespace(connected=False)
        self.watched, self.closed, self.connects = [], 0, 0

    async def connect(self):
        self.client, self.connects = SimpleNamespace(connected=True), self.connects + 1

    async def close(self):
        self.client, self.closed = SimpleNamespace(connected=False), self.closed + 1

    async def watch_spots(self, logicals):
        self.watched = list(logicals)
        return {}

    async def unwatch_spots(self, logicals):
        self.watched = []

    def last_quote(self, logical):
        return Quote(logical, 1.0, 1.0002, datetime.now(UTC)) if logical in self.watched else None


def service():
    main = Fake("icmarkets")
    main.client = SimpleNamespace(connected=True)
    rt = SimpleNamespace(store=Store(), broker=main, s=SimpleNamespace(broker="icmarkets"))
    extra = Fake("pepperstone")
    return QuoteService(rt, symbols=lambda: ["EURUSD"], extra_factory=lambda main_name: extra), main, extra


def test_off_by_default_holds_and_serves_nothing():
    q, main, extra = service()
    asyncio.run(q.step())
    assert not q.on and main.watched == [] and extra.connects == 0
    snap = q.snapshot()
    assert snap["on"] is False and snap["brokers"] == {} and snap["errors"] == {}


def test_on_watches_both_brokers_and_serves_their_prices():
    q, main, extra = service()
    asyncio.run(q.set(True))
    asyncio.run(q.step())
    snap = q.snapshot()
    assert snap["on"] and extra.connects == 1
    assert set(snap["brokers"]) == {"icmarkets", "pepperstone"}
    assert snap["brokers"]["pepperstone"]["quotes"]["EURUSD"]["ask"] == 1.0002


def test_off_again_drops_the_subscriptions_and_the_second_connection():
    q, main, extra = service()
    asyncio.run(q.set(True))
    asyncio.run(q.step())
    assert asyncio.run(q.set(False)) is True
    assert main.watched == [] and extra.closed >= 1 and q.extra is None
    asyncio.run(q.step())
    assert extra.connects == 1                               # nothing reconnects while off


def test_a_second_broker_that_cannot_connect_is_retried_later_and_never_stops_the_first():
    q, main, extra = service()
    clock = [1000.0]
    q.clock = lambda: clock[0]

    async def boom():
        raise OSError("down")
    extra.connect = boom
    asyncio.run(q.set(True))
    asyncio.run(q.step())
    assert "extra" in q.errors and main.watched == ["EURUSD"]
    asyncio.run(q.step())                                    # inside the retry wait: not tried again
    assert extra.connects == 0


def test_the_logger_reads_the_traders_quotes_and_names_a_switched_off_trader():
    snap = {"on": True, "at": datetime.now(UTC).timestamp(),
            "brokers": {"icmarkets": {"quotes": {"EURUSD": {"bid": 1.0, "ask": 1.0001, "age_s": 2}}, "not_watched": {}}}}
    client = SimpleNamespace(_json=lambda m, p, b=None: snap)
    feed = S.TraderFeed(client)
    asyncio.run(feed.refresh())
    ic, pep = S.FeedBroker(feed, "icmarkets"), S.FeedBroker(feed, "pepperstone")
    assert abs(ic.last_quote("EURUSD").spread - 0.0001) < 1e-12 and pep.last_quote("EURUSD") is None
    snap["on"] = False
    asyncio.run(feed.refresh())
    assert not feed.ok and "switched off" in feed.error


def test_the_logger_through_the_trader_writes_a_sample(tmp_path):
    snap = {"on": True, "at": datetime.now(UTC).timestamp(), "brokers": {
        b: {"quotes": {"EURUSD": {"bid": 1.0, "ask": 1.0002, "age_s": 1}}, "not_watched": {}} for b in S.BROKERS}}
    client = SimpleNamespace(_json=lambda m, p, b=None: snap)
    n = S.run_via_trader(1, data=tmp_path, results=tmp_path / "res", client=client)
    day = datetime.now(UTC).date().isoformat()
    text = (tmp_path / "brokers" / "spreads" / f"{day}.csv").read_text()
    assert n == 1 and "icmarkets,EURUSD" in text and "pepperstone,EURUSD" in text


def test_the_collector_samples_only_while_the_trader_has_quotes_on(tmp_path):
    snap = {"on": False}
    client = SimpleNamespace(_json=lambda m, p, b=None: dict(snap, at=datetime.now(UTC).timestamp(), brokers={
        b: {"quotes": {"EURUSD": {"bid": 1.0, "ask": 1.0002, "age_s": 1}}, "not_watched": {}} for b in S.BROKERS}))
    col = S.AutoCollector(data=tmp_path, results=tmp_path / "res", client=client)
    day = datetime.now(UTC).date().isoformat()
    file = tmp_path / "brokers" / "spreads" / f"{day}.csv"
    assert col.tick() == 0 and not file.exists()                       # off: nothing written
    snap["on"] = True
    assert col.tick() >= 2 and "icmarkets,EURUSD" in file.read_text()  # on: collected at once, no retry wait
    snap["on"] = False
    assert col.tick() == 0 and (tmp_path / "res" / "SPREADS.md").exists()   # off: the summary of what it got


def test_the_collector_survives_a_trader_without_quotes(tmp_path):
    def refuse(m, p, b=None):
        raise RuntimeError("404")
    col = S.AutoCollector(data=tmp_path, client=SimpleNamespace(_json=refuse))
    assert col.tick() == 0 and col.tick() == 0
