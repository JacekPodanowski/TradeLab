"""Each demo trade beside its backtest twin (analyzer/twin.py, T-155): the twin is the real engine on hand-built bars;
a perfect demo pairs everything with no gap, a trade the demo missed shows as missed, a slipped fill shows its gap."""
from datetime import timedelta, timezone

import pytest

from tradelab.analyzer import twin
from tradelab.backtest.engine import TRADE_FIELDS, TWIN_FIELDS, BackfillEngine
from tradelab.market.bar_cache import resample

from .test_backtest import FREE, T0, flat, m15, strategy

UTC = timezone.utc
NOW = T0 + timedelta(days=1)
# three long signals (volume 7), each followed by a run to its 2R target
BARS = ([(1.1, 1.1, 7, ()), (1.1, 1.1021, 0, (1.1021,))] + flat(1.1021, 2)) + \
       ([(1.1021, 1.1021, 7, ()), (1.1021, 1.1042, 0, (1.1042,))] + flat(1.1042, 2)) + \
       ([(1.1042, 1.1042, 7, ()), (1.1042, 1.1063, 0, (1.1063,))] + flat(1.1063, 2))


class Cache:
    def covered_until(self, symbol, at):
        return NOW


def engine_replay(path, symbol, tf, a, b, cache):
    m1 = []
    for k, (o, c, vol, pth) in enumerate(BARS):
        m1 += m15(T0 + timedelta(minutes=15 * k), o, c, vol, pth)
    eng = BackfillEngine(costs=FREE)
    eng.twin = True
    st = eng.start(path, "EURUSD", "M15", T0, T0 + timedelta(minutes=15 * len(BARS)), {"M15": []})
    st = eng.run_month(st, {"M15": resample(m1, "M15"), "M1": m1})
    return eng.finish(st)


@pytest.fixture
def repo(tmp_path):
    p = tmp_path / "strategies" / "bt" / "v1.tsf.yaml"
    p.parent.mkdir(parents=True)
    p.write_text(strategy(tmp_path).read_text(encoding="utf-8"), encoding="utf-8")
    return tmp_path


def demo_from_twin(repo):
    """The demo's trades and signal decisions exactly as the twin traded them."""
    tw = twin.twin_side(engine_replay(repo / "strategies" / "bt" / "v1.tsf.yaml", "EURUSD", "M15", None, None, None))
    trades, signals = [], []
    for i, t in enumerate(tw):
        trades.append({"id": f"p{i}", "variant": "bt@v1", "symbol": "EURUSD", "tf": "M15", "side": t["side"],
                       "t_in": t["t_in"], "t_out": t["t_out"], "px_in": t["px"], "exit": t["exit"], "r": t["r"]})
        signals.append({"position_id": f"p{i}", "bar_time": t["signal"].isoformat(), "sl": 1.0})
    return trades, signals


REGISTRY = [{"strategy": "bt@v1", "first_seen": T0.isoformat(), "last_seen": T0.isoformat()}]


def check(repo, trades, signals):
    return twin.run(repo, repo / "data", trades, signals, REGISTRY, NOW, cache=Cache(), replay=engine_replay)


def test_the_engine_adds_the_fill_and_signal_only_for_the_twin(tmp_path):
    s = engine_replay(strategy(tmp_path), "EURUSD", "M15", None, None, None)
    assert s["trade_fields"] == TRADE_FIELDS + TWIN_FIELDS and len(s["trade_log"]) == 3
    row = dict(zip(s["trade_fields"], s["trade_log"][0]))
    assert row["fill"] == pytest.approx(1.1) and row["signal"].startswith("2026-03-02T00:15")   # the signal bar's close, as the Trader stamps it
    assert BackfillEngine().twin is False                                  # backfill cells keep their shape


def test_a_perfect_twin_pairs_everything_with_no_gap(repo):
    trades, signals = demo_from_twin(repo)
    rows, pairs = check(repo, trades, signals)
    r = rows[0]
    assert (r["paired"], r["missed"], r["extra"], r["tracks"]) == (3, 0, 0, 1)
    assert r["gap_e"] == pytest.approx(0) and r["entry_gap_r"] == pytest.approx(0) and r["same_exit"] == 1.0
    assert r["verdict"] == "n < 100: descriptive" and {p["kind"] for p in pairs} == {"pair"}


def test_a_trade_the_demo_never_took_shows_as_missed(repo):
    trades, signals = demo_from_twin(repo)
    rows, pairs = check(repo, trades[:1] + trades[2:], signals)              # a feed gap ate the second signal
    assert (rows[0]["paired"], rows[0]["missed"], rows[0]["extra"]) == (2, 1, 0)
    assert [p["kind"] for p in pairs].count("missed") == 1


def test_a_slipped_fill_shows_its_gap(repo):
    trades, signals = demo_from_twin(repo)
    trades[0] = {**trades[0], "px_in": trades[0]["px_in"] + 0.0005, "r": trades[0]["r"] - 0.5}   # half a 10-pip R
    rows, _ = check(repo, trades, signals)
    assert rows[0]["paired"] == 3 and rows[0]["entry_gap_r"] == pytest.approx(0.5 / 3)
    assert rows[0]["worst"][0]["r_gap"] == pytest.approx(-0.5)


def test_without_a_signal_bar_the_entry_within_one_bar_pairs():
    t = {"side": "long", "signal": T0, "t_in": T0 + timedelta(minutes=15), "t_out": NOW, "r": 1.0, "exit": "TP"}
    d = {"side": "long", "signal": None, "t_in": T0 + timedelta(minutes=20), "id": "x"}
    far = {**d, "t_in": T0 + timedelta(minutes=40)}
    assert twin.pair([d], [t], "M15")[0] == [(d, t)]
    assert twin.pair([far], [t], "M15") == ([], [t], [far])                 # extra on the demo, missed by it


def test_a_version_runs_until_now_only_while_the_newest_load_lists_it():
    reg = [{"strategy": "a@v1", "first_seen": "2026-03-01T00:00:00+00:00", "last_seen": "2026-03-10T00:00:00+00:00"},
           {"strategy": "b@v1", "first_seen": "2026-03-01T00:00:00+00:00", "last_seen": "2026-03-05T00:00:00+00:00"}]
    now = T0.replace(day=20)
    w = twin.windows(reg, now, days=30)
    assert w["a@v1"][1] == now and w["b@v1"][1].day == 5                   # b was unloaded on the 5th
    assert twin.windows(reg, now, days=12)["a@v1"][0] == now - timedelta(days=12)


def test_the_report_concludes_nothing_under_100_pairs_and_flags_a_real_gap(repo):
    trades, signals = demo_from_twin(repo)
    rows, pairs = check(repo, trades, signals)
    text = twin.report(rows, NOW)
    assert "bt@v1" in text and "n < 100: descriptive" in text
    assert twin.csv_text(pairs).splitlines()[0] == ",".join(twin.CSV_COLS)
    big = twin._summary({"variant": "x@v1", "family": "x", "from": "", "to": "", "tracks": 1, "missed": 0, "extra": 0,
                         "errors": [], "pairs": [{"r_gap": -0.3 + 0.01 * (i % 3), "same_exit": True, "entry_gap_r": None,
                                                   "row": ({"id": i, "symbol": "S", "tf": "M15", "side": "long",
                                                            "t_in": T0, "r": 0.0, "exit": "TP"}, {"r": 0.3, "exit": "TP"})}
                                                  for i in range(120)]}, half=0.1)
    assert big["verdict"] == "WORSE than its backtest" and len(big["worst"]) == twin.WORST
