"""A harvested draft's dry run on our bars before it is imported (src/tradelab/research/dryrun.py)."""
from datetime import datetime, timedelta, timezone

import numpy as np

from tradelab.formations import data as bars
from tradelab.research import dryrun
from tradelab.strategy import synthetic

UTC = timezone.utc
START = datetime(2025, 1, 6, tzinfo=UTC)
END = START + timedelta(days=420)


class Cache:
    """Synthetic EURUSD M1 in the Lab cache's month shape (formations/data.py reads `_arrays`)."""

    def __init__(self, empty=False):
        s = synthetic.m1("EURUSD", days=0 if empty else 420, seed=5, start=START)
        self.rows = np.column_stack([s.time, s.open, s.high, s.low, s.close, s.volume]) if len(s) else np.zeros((0, 6))

    def _arrays(self, symbol, y, m):
        a = datetime(y, m, 1, tzinfo=UTC).timestamp()
        b = datetime(y + (m == 12), m % 12 + 1, 1, tzinfo=UTC).timestamp()
        return self.rows[(self.rows[:, 0] >= a) & (self.rows[:, 0] < b)]


def _formation(detect: str) -> dict:
    return {"formation": "1", "id": "x", "name": "x", "kind": "test", "description": "x",
            "market": {"symbols": ["EURUSD"], "timeframes": ["H1"]},
            "session": {"timezone": "UTC", "windows": [["00:00", "23:59"]]},
            "indicators": {"atr": {"fn": "atr", "length": 14}, "ma": {"fn": "ema", "length": 20},
                           "sr": {"fn": "sr_levels"}},
            "detect": {"long": detect}, "claim": {"horizon_bars": 10, "direction": "with", "move_atr": 1.0},
            "status": "untested"}


def test_a_condition_that_can_never_be_true_is_refused():
    bars.clear()
    why = dryrun.check(_formation("close > sr.resistance"), "formation", Cache(), END)
    assert why.startswith("never fires: true on 0 of") and "EURUSD H1" in why


def test_a_state_is_refused_and_an_event_passes():
    bars.clear()
    why = dryrun.check(_formation("close > ma"), "formation", Cache(), END)
    assert why.startswith("a state, not a one-bar event")
    assert dryrun.check(_formation("cross_above(close, ma)"), "formation", Cache(), END) is None


def test_no_bars_no_verdict():
    bars.clear()
    assert dryrun.check(_formation("close > sr.resistance"), "formation", Cache(empty=True), END) is None


def _strategy(filters) -> dict:
    return {"tsf": "1.2", "meta": {"id": "x", "version": 1, "name": "x"},
            "market": {"symbols": ["EURUSD"], "timeframes": ["H1"]},
            "session": {"timezone": "UTC", "entry_windows": [["00:00", "23:59"]]},
            "indicators": {"atr": {"fn": "atr", "length": 14}, "ma": {"fn": "ema", "length": 20}},
            "filters": filters,
            "open": {"long": {"trigger": "cross_below(close, ma - atr * 0.5)"},
                     "short": {"trigger": "cross_above(close, ma + atr * 0.5)"}},
            "close": {"stop_loss": {"atr": 1.0}, "take_profit": {"atr": 1.0}}}


def test_filters_that_block_every_entry_are_refused_by_name():
    bars.clear()
    both = [{"name": "below", "when": "close < ma - atr * 0.5"}, {"name": "above", "when": "close > ma + atr * 0.5"}]
    why = dryrun.check(_strategy(both), "strategy", Cache(), END)
    assert why.startswith("never enters: the trigger is true on") and "`above`" in why and "long side" in why


def test_each_side_its_own_filter_passes():
    bars.clear()
    sides = {"long": [{"name": "below", "when": "close < ma - atr * 0.5"}],
             "short": [{"name": "above", "when": "close > ma + atr * 0.5"}]}
    assert dryrun.check(_strategy(sides), "strategy", Cache(), END) is None


def test_a_filter_that_reads_the_position_is_never_a_refusal():
    bars.clear()
    assert dryrun.check(_strategy([{"name": "flat", "when": "position == 0"}]), "strategy", Cache(), END) is None
