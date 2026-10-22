"""The analyzer's findings (analyzer/segments.py): MFE/MAE and regime tags from the bar cache without lookahead,
segment findings under Benjamini-Hochberg, the MFE/MAE checks and findings.csv."""
import random
from datetime import datetime, timedelta, timezone

import numpy as np
import pytest

from tradelab.analyzer import segments as S
from tradelab.analyzer.reports import FINDINGS_COLS, findings_csv
from tradelab.broker.base import TF_MINUTES, Bar
from tradelab.strategy import synthetic
from tradelab.symbols import trading_day

UTC = timezone.utc
START = datetime(2025, 1, 6, tzinfo=UTC)


class FakeCache:
    """Bars from synthetic M1, the bar cache's contract: bars opening in [a, b), their minutes read up to `until`."""

    def __init__(self, days=420, cut: datetime | None = None):
        self.m1 = synthetic.m1("EURUSD", days=days, seed=5, start=START)
        if cut is not None:                                    # the future after `cut` is different
            k = self.m1.time >= cut.timestamp()
            self.m1.close[k] += 0.05
            self.m1.high[k] += 0.08
            self.m1.low[k] += 0.02
        self.series = {}

    def covered_until(self, symbol, at):
        return datetime.fromtimestamp(self.m1.time[-1] + 60, UTC)

    def load(self, symbol, tf, a, b, until=None):
        if tf not in self.series:
            self.series[tf] = synthetic.resample(self.m1, tf, trading_day(symbol))
        s = self.series[tf]
        z = (until or b).timestamp()
        step = TF_MINUTES[tf] * 60
        ok = (s.time >= a.timestamp()) & (s.time < b.timestamp())
        if tf != "M1":
            ok &= s.time + step <= z                                           # a bar is whole by `until`
        return [Bar(datetime.fromtimestamp(t, UTC), o, h, lo, c, v)
                for t, o, h, lo, c, v in zip(s.time[ok], s.open[ok], s.high[ok], s.low[ok], s.close[ok], s.volume[ok])]


def trade(i, t_in, r=0.5, side="long", px=None, sl=None, variant="alpha@v1", exit_="SL", tp0=None, hours=3, symbol="EURUSD"):
    return {"id": f"T{i}", "variant": variant, "family": variant.split("@")[0], "symbol": symbol, "tf": "M15",
            "side": side, "t_in": t_in, "t_out": t_in + timedelta(hours=hours), "day": t_in.date().isoformat(),
            "px_in": px, "sl0": sl, "tp0": tp0, "r": r, "exit": exit_}


def test_mfe_and_mae_are_the_extremes_between_fill_and_exit(tmp_path):
    c = FakeCache(days=420)
    t_in = START + timedelta(days=400, hours=10)
    t_in = t_in + timedelta(days=(7 - t_in.weekday()) % 7)                  # a Monday: the market is open
    m1 = c.m1
    k = int(np.searchsorted(m1.time, t_in.timestamp()))
    px = float(m1.open[k])
    t = trade(1, t_in, px=px, sl=px - 0.002)
    assert S.tag([t], tmp_path, c) == 1
    z = int(np.searchsorted(m1.time, (t_in + timedelta(hours=3)).timestamp()))
    assert t["mfe_r"] == pytest.approx((m1.high[k:z].max() - px) / 0.002, abs=1e-3)
    assert t["mae_r"] == pytest.approx((m1.low[k:z].min() - px) / 0.002, abs=1e-3)
    assert t["vol_reg"] in ("low", "mid", "high") and t["trend_reg"] in ("up", "down", "flat")
    t2 = trade(1, t_in, px=px, sl=px - 0.002)
    S.tag([t2], tmp_path, None)                                              # the second time: from tags.json
    assert t2["mfe_r"] == t["mfe_r"]


def test_regime_tags_never_look_past_the_entry(tmp_path):
    t_in = START + timedelta(days=380, hours=12)
    t_in = t_in + timedelta(days=(8 - t_in.weekday()) % 7)                  # a Tuesday
    same = FakeCache(days=420).load("EURUSD", "D1", t_in - timedelta(days=420), t_in, until=t_in)
    changed = FakeCache(days=420, cut=t_in).load("EURUSD", "D1", t_in - timedelta(days=420), t_in, until=t_in)
    assert [b.close for b in same] == [b.close for b in changed]
    from tradelab.strategy.series import BarSeries
    a = S._d1_tags(BarSeries.from_bars(FakeCache(days=420).load("EURUSD", "D1", START, t_in + timedelta(days=30)), "D1"), t_in)
    b = S._d1_tags(BarSeries.from_bars(changed, "D1"), t_in)
    assert a == b and a[0] is not None


def _trades(n, rule, variant="alpha@v1", seed=1):
    rng = random.Random(seed)
    out = []
    for i in range(n):
        t_in = START + timedelta(days=i // 4, hours=(i % 4) * 3 + 8)
        out.append(trade(f"{variant}{i}", t_in, r=rule(t_in, rng), variant=variant))
    return out


def test_a_planted_segment_is_found_and_noise_is_not():
    planted = _trades(400, lambda t, rng: (1.0 if t.hour == 11 else -0.2) + rng.gauss(0, 0.5))
    rows = S.findings(planted)
    kept = [r for r in rows if r["kept"]]
    assert any(r["dim"] == "hour" and r["value"] == "11" and r["effect"] > 1.0 for r in kept)
    assert all(r["n"] >= S.MIN_SEG and r["n_rest"] >= S.MIN_SEG for r in rows if r["kind"] == "segment")
    noise = _trades(400, lambda t, rng: rng.gauss(0, 1.0), variant="beta@v1", seed=9)
    assert not [r for r in S.findings(noise) if r["kept"]]


def test_bh_counts_every_variant_ever_tried():
    weak = _trades(200, lambda t, rng: (0.3 if t.hour == 11 else 0.0) + rng.gauss(0, 0.8), seed=4)
    alone = {(r["dim"], r["value"]): r["q"] for r in S.findings(weak) if r["kind"] == "segment"}
    many = {(r["dim"], r["value"]): r["q"] for r in S.findings(weak, {"alpha": 40}) if r["kind"] == "segment"}
    assert all(many[k] >= alone[k] for k in alone) and any(many[k] > alone[k] for k in alone)


def test_mfe_checks_and_the_csv():
    ts_ = []
    for i in range(20):
        t = trade(i, START + timedelta(days=i), r=-1.0, tp0=1.2)
        t["mfe_r"] = 1.3                                                    # every loser was +1.3R first
        ts_.append(t)
    for i in range(20):
        t = trade(100 + i, START + timedelta(days=i, hours=5), r=0.4, exit_="TIME", tp0=1.2)
        t["mfe_r"] = 0.8
        ts_.append(t)
    rows = S.findings(ts_)
    got = {r["dim"]: r for r in rows if r["kind"] == "mfe"}
    assert got["losers_mfe_1r"]["kept"] and got["losers_mfe_1r"]["effect"] == 1.0
    assert got["winners_reach_tp"]["kept"] and got["winners_reach_tp"]["e"] == 0.8

    class M:
        findings = rows
    lines = findings_csv(M()).splitlines()
    assert lines[0].split(",") == FINDINGS_COLS and len(lines) == len(rows) + 1


def test_charts_are_written_per_family_and_old_ones_removed(tmp_path):
    from tradelab.analyzer import charts
    (tmp_path / "charts").mkdir()
    (tmp_path / "charts" / "gone_equity.svg").write_text("<svg/>", encoding="utf-8")
    (tmp_path / "charts" / "gone_hours.svg").write_text("<svg/>", encoding="utf-8")
    (tmp_path / "charts" / "disc_nas100_h1_1_up01_shape.svg").write_text("<svg/>", encoding="utf-8")   # discover.py's
    ts_ = _trades(60, lambda t, rng: rng.gauss(0.1, 1.0)) + _trades(60, lambda t, rng: rng.gauss(0, 1.0), variant="alpha@v2")
    assert charts.write(tmp_path, {"alpha": ts_}) == ["alpha_equity.svg", "alpha_hours.svg"]
    eq = (tmp_path / "charts" / "alpha_equity.svg").read_text(encoding="utf-8")
    assert eq.startswith("<svg") and "alpha@v1" in eq and "alpha@v2" in eq and eq.count("<polyline") == 2
    assert not (tmp_path / "charts" / "gone_equity.svg").exists() and not (tmp_path / "charts" / "gone_hours.svg").exists()
    assert (tmp_path / "charts" / "disc_nas100_h1_1_up01_shape.svg").exists()         # T-163: another writer's chart stays
    assert charts.equity("x", {}) is None and charts.hours("x", []) is None
