from datetime import UTC, datetime

from tradelab.broker.base import Bar
from tradelab.market.bar_cache import BarCache
from tradelab.research import pcbars


class FakeVps:
    """A VPS cache holding January 2024 only."""
    name = "fake"

    def __init__(self):
        self.calls = []

    def fetch(self, symbol, tf, start, end):
        self.calls.append((start, end))
        if start.month != 1:
            raise LookupError("not in the VPS's bar cache")
        return [Bar(start, 1.0, 1.0, 1.0, 1.0, 1.0)]


def test_months_are_calendar_months_up_to_now():
    ms = list(pcbars.months(datetime(2023, 12, 1, tzinfo=UTC), datetime(2024, 2, 10, tzinfo=UTC)))
    assert [(a.month, b.month, b.day) for a, b in ms] == [(12, 1, 1), (1, 2, 1), (2, 2, 10)]


def test_pull_fills_what_the_vps_has_and_lists_the_rest(tmp_path):
    src = FakeVps()
    cache = BarCache(tmp_path, src)
    now = datetime(2024, 3, 5, tzinfo=UTC)
    res = pcbars.pull(cache, ["XAUUSD"], datetime(2024, 1, 1, tzinfo=UTC), now, say=lambda s: None)
    assert res["XAUUSD"]["bars"] >= 1                       # one bar per slice the cache asks for
    assert res["XAUUSD"]["skipped"] == ["2024-02", "2024-03"]
    n = len(src.calls)
    pcbars.pull(cache, ["XAUUSD"], datetime(2024, 1, 1, tzinfo=UTC), now, say=lambda s: None)
    assert len(src.calls) == n + 2            # January is covered now: only the two missing months are asked again


class AllMonths:
    name = "fake"

    def fetch(self, symbol, tf, start, end):
        return [Bar(start, 1.0, 1.0, 1.0, 1.0, 1.0)]


def test_parallel_pull_keeps_every_months_coverage(tmp_path):
    cache = BarCache(tmp_path, AllMonths())
    since, now = datetime(2023, 1, 1, tzinfo=UTC), datetime(2024, 1, 1, tzinfo=UTC)
    res = pcbars.pull(cache, ["XAUUSD", "EURUSD"], since, now, say=lambda s: None, workers=8)
    assert res["XAUUSD"]["skipped"] == [] and res["EURUSD"]["bars"] >= 12
    for sym in ("XAUUSD", "EURUSD"):                        # no month's coverage lost to a racing write
        assert cache.missing(sym, "M1", since, now) == []
