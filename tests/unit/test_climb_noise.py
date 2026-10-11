"""T-82: the climb's noise test (evolver/noise.py, climb.py; tools audit A-27 part 3). A shuffled price path keeps
the bars' moves and each hour's volatility but not their order or a time-of-day drift; a pick must beat the same
climb on such paths; a null chain records nothing; a finished chain can be retested once."""
import gzip
import io
from datetime import datetime, timedelta, timezone

import numpy as np
import yaml

from tradelab.backtest.run import backtest
from tradelab.evidence import Ledger, gate
from tradelab.evolver.climb import Climber
from tradelab.evolver.noise import NoiseCache, noise_cache, pieces
from tradelab.evolver.store import Store
from tradelab.market.bar_cache import BarCache

from .test_climb import cells, drive
from .test_evolver import FAM, NOW, ROOT, Fake, events, repo

UTC = timezone.utc
T0 = datetime(2020, 1, 1, tzinfo=UTC)
DAYS = 60                                         # Jan + Feb 2020: 12 blocks of 5 days, every piece used once
SYM = "BTCUSD"                                    # the UTC trading day: a day is a calendar day


class Source:
    name = "test"

    def fetch(self, *a):
        raise LookupError("cache only")


def planted(tmp_path, drift_hour=14, wild_hour=9, seed=3) -> BarCache:
    """Two months of M1 bars every minute: hour `drift_hour` (UTC) rises 0.1% an hour, hour `wild_hour` is 5x as
    volatile as the rest, every other move is noise."""
    rng = np.random.default_rng(seed)
    n = DAYS * 1440
    t = T0.timestamp() + 60 * np.arange(n)
    hour = (np.arange(n) // 60) % 24
    sd = np.where(hour == wild_hour, 5e-4, 1e-4)
    r = rng.normal(0, 1, n) * sd + np.where(hour == drift_hour, 1e-3 / 60, 0.0)
    close = 100 * np.exp(np.cumsum(r))
    open_ = np.r_[100.0, close[:-1]]
    hi = np.maximum(open_, close) * (1 + 2e-5)
    lo = np.minimum(open_, close) * (1 - 2e-5)
    rows = np.c_[t, open_, hi, lo, close, np.ones(n)]
    cache = BarCache(tmp_path / "bars", Source())
    d = cache.dir(SYM)
    d.mkdir(parents=True)
    for m in (1, 2):
        part = rows[[datetime.fromtimestamp(x, UTC).month == m for x in t]]
        buf = io.StringIO()
        buf.write("time,open,high,low,close,volume\n")
        np.savetxt(buf, part, delimiter=",", fmt=["%d", "%.10f", "%.10f", "%.10f", "%.10f", "%d"])
        (d / f"2020-{m:02d}.csv.gz").write_bytes(gzip.compress(buf.getvalue().encode()))
    cache._save_coverage(SYM, "M1", [[t[0], t[-1] + 60]])
    return cache


END = (T0 + timedelta(days=DAYS)).timestamp()


def path(cache, seed=1, block_days=5):
    return NoiseCache(cache, SYM, seed, block_days, END)


def m1(c) -> np.ndarray:
    return np.concatenate([c._arrays(SYM, 2020, 1), c._arrays(SYM, 2020, 2)])


def hourly(rows):
    """Each hour's log move (close to close) and its UTC hour."""
    lc = np.log(rows[:, 4])
    h = (rows[:, 0].astype(np.int64) // 3600) % 24
    ends = np.flatnonzero(np.r_[h[1:] != h[:-1], True])
    moves = np.diff(np.r_[np.log(rows[0, 1]), lc[ends]])
    return moves, h[ends]


def test_a_path_uses_every_hour_once_in_another_order(tmp_path):
    real = planted(tmp_path)
    a, b = m1(real), m1(path(real))
    assert a.shape == b.shape and np.array_equal(a[:, 0], b[:, 0])          # the same minutes
    assert np.isclose(np.log(b[-1, 4]), np.log(a[-1, 4]), atol=1e-9)         # the whole move kept (every piece once)
    assert np.isclose(b[0, 1], a[0, 1])                                      # starts at the real price
    assert (b[:, 2] >= np.maximum(b[:, 1], b[:, 4]) - 1e-9).all() and (b[:, 3] <= np.minimum(b[:, 1], b[:, 4]) + 1e-9).all()
    ra, _ = hourly(a)
    rb, _ = hourly(b)
    assert abs(np.corrcoef(ra, rb)[0, 1]) < 0.3                              # another order
    assert np.array_equal(m1(path(real, seed=1)), b)                         # a seed is one path ...
    assert not np.array_equal(m1(path(real, seed=2)), b)                     # ... another seed another


def test_a_path_keeps_each_hours_volatility_but_no_time_of_day_drift(tmp_path):
    real = planted(tmp_path)
    ra, ha = hourly(m1(real))
    rb, hb = hourly(m1(path(real)))
    assert ra[ha == 14].mean() > 5e-4                                        # the planted drift ...
    assert abs(rb[hb == 14].mean() - rb.mean()) < 1e-4                       # ... is gone from the path
    ratio = rb[hb == 9].std() / rb[hb != 9].std()
    assert ratio > 3                                                         # the wild hour stays wild


def test_every_timeframe_is_built_from_the_paths_m1(tmp_path):
    real = planted(tmp_path)
    p = path(real)
    a, z = T0 + timedelta(days=10), T0 + timedelta(days=12)
    h1, m = p.load_rows(SYM, "H1", a, z), p.load_rows(SYM, "M1", a, z)
    assert len(h1) == 48
    first = m[(m[:, 0] >= h1[0, 0]) & (m[:, 0] < h1[0, 0] + 3600)]
    assert h1[0, 1] == first[0, 1] and h1[0, 4] == first[-1, 4] and h1[0, 2] == first[:, 2].max()
    assert not np.array_equal(h1, real.load_rows(SYM, "H1", a, z))


def test_a_backtest_runs_on_a_path(tmp_path):
    real = planted(tmp_path)
    doc = {"tsf": "1.1", "meta": {"id": "nz", "version": 1}, "market": {"symbols": [SYM], "timeframes": ["H1"]},
           "session": {"timezone": "UTC", "days": ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]},
           "indicators": {"atr": {"fn": "atr", "length": 14}},
           "open": {"long": {"trigger": "close > open"}, "one_position": True},
           "close": {"stop_loss": {"atr": 1.0}, "take_profit": {"r": 1}}}
    a, z = T0 + timedelta(days=7), T0 + timedelta(days=DAYS)
    nz = {"seed": 4, "block_days": 5, "until": datetime.fromtimestamp(END, UTC).isoformat()}
    on_noise = backtest(doc, SYM, "H1", a, z, cache=real, noise=nz)
    on_real = backtest(doc, SYM, "H1", a, z, cache=real)
    assert on_noise["trades"] > 50 and on_real["trades"] > 50
    assert on_noise["trade_log"] != on_real["trade_log"]
    assert noise_cache(real, SYM, nz) is noise_cache(real, SYM, nz)          # one path per process, built once
    assert len(pieces(real, SYM, END)) == DAYS * 24


def test_the_noise_gate():
    g = gate("decide.climb_noise")
    assert g.param("climb_noise", "paths") == 100 and g.param("climb_noise", "alpha") == 0.02
    assert g.test(gain=0.06, nulls=[0.01] * 99 + [0.07], record=False)       # p = 2/101 <= 0.02
    v = g.test(gain=0.06, nulls=[0.07, 0.06], record=False)                  # 2 as good: p >= 3/101 already
    assert not v and "2 of 2" in v.why
    assert not g.test(gain=0.06, nulls=[0.0] * 50, record=False)             # not every path ran yet


# ---------------- the climb with the noise test (the fake backtest of test_evolver.py) ----------------
class NoiseFake(Fake):
    """The planted edge exists on the real prices only; `overfit`: on every path too (what the climb finds there is
    no edge of the market's, so the test must refuse it)."""

    def __init__(self, features, overfit=False, noise_calls=None):
        super().__init__(features)
        self.overfit, self.noise_calls = overfit, noise_calls

    def __call__(self, doc, symbol, tf, start, end, cache=None, noise=None):
        if noise is None:
            return super().__call__(doc, symbol, tf, start, end, cache)
        if self.noise_calls is not None:
            self.noise_calls.append((noise, end))
        if self.overfit:
            return super().__call__(doc, symbol, tf, start, end, cache)
        return Fake()(doc, f"{symbol}{noise['seed']}", tf, start, end, cache)


FILTER = {"trend_h1_l": (0.9, 0.2, -0.9)}


def noise_repo(tmp_path, paths=2, alpha=0.34, on=True, retest=()):
    """The test repo with 2 paths at 0.34: p = 1/3 when no null reaches the gain, 2/3 at the first that does (the
    real 100 at 0.02 is the same rule, 50 times the runs)."""
    root = repo(tmp_path)
    text = (ROOT / "control" / "evidence.yaml").read_text(encoding="utf-8")
    old = "{method: climb_noise, paths: {value: 100, min: 100, max: 1000}, alpha: {value: 0.02, min: 0.01, max: 0.02}}"
    assert old in text
    (root / "control" / "evidence.yaml").write_text(text.replace(old, f"{{method: climb_noise, paths: {paths}, alpha: {alpha}}}"),
                                                    encoding="utf-8")
    set_noise(root, on, retest)
    return root


def set_noise(root, on=True, retest=()):
    p = root / "control" / "evolution.yaml"
    cfg = yaml.safe_load(p.read_text(encoding="utf-8"))
    cfg["climb"].update(noise_test=on, noise_retest=list(retest))
    p.write_text(yaml.safe_dump(cfg, sort_keys=False), encoding="utf-8")


def test_a_pick_that_beats_the_noise_becomes_a_version(tmp_path):
    root, data = noise_repo(tmp_path), tmp_path / "data"
    cells(root, data)
    calls = []
    drive(root, data, NoiseFake(FILTER, noise_calls=calls))
    chain = Store(data).chains(FAM)[-1]
    nt = chain["noise"]
    assert chain["outcome"] == "new" and nt["ok"] and len(nt["nulls"]) == 2 and nt["k"] == 0
    assert nt["gain"] > max(x["gain"] for x in nt["nulls"])
    lin = yaml.safe_load((root / "strategies" / FAM / "v2.tsf.yaml").read_text(encoding="utf-8"))["meta"]["lineage"]
    assert lin["evidence"]["noise"] == {"gain": nt["gain"], "k": 0, "paths": 2, "p": round(1 / 3, 4), "alpha": 0.34}
    train_end = Climber(root, data, now=NOW).climb_window()["train"][1]
    assert {n["seed"] for n, _ in calls} == {1, 2}
    assert all(n["until"] == train_end and end <= datetime.fromisoformat(train_end) for n, end in calls)  # train only
    reg = [r for r in Store(data).registry(FAM) if r.get("ledger")]
    assert len(Ledger(data).pool(f"evolver:{FAM}")) == len(reg)               # the nulls are no trials
    assert all("/N" not in r["search"] for r in Store(data).registry(FAM))
    assert all("/N" not in str(e.get("search")) for e in events(data))
    kept = {p.stem for p in (data / "evolver" / "runs").glob("*.json")}
    st = Store(data).state()
    assert not st.get("parked") and not st.get("search")
    assert len(kept) <= chain["backtests"] - sum(x["backtests"] for x in nt["nulls"])   # the nulls' runs are gone
    from tradelab.evolver.report import evolutions_md
    assert "Noise test (the same climb on shuffled prices): **passed**" in evolutions_md(data, now=NOW)


def test_a_climb_that_finds_as_much_on_noise_makes_no_version(tmp_path):
    root, data = noise_repo(tmp_path), tmp_path / "data"
    cells(root, data)
    drive(root, data, NoiseFake(FILTER, overfit=True))
    chain = Store(data).chains(FAM)[-1]
    assert chain["outcome"] == "noise" and not chain["noise"]["ok"]
    assert len(chain["noise"]["nulls"]) == 1                                  # 1 of 1 as good: 2/3 > 0.34, stop
    assert not (root / "strategies" / FAM / "v2.tsf.yaml").exists() and not events(data, "NEW")
    assert any(e["event"] == "REFUSED" and "shuffled prices" in e["why"] for e in events(data))


def test_a_finished_chain_is_retested_once_and_nothing_else_changes(tmp_path):
    root, data = noise_repo(tmp_path, on=False), tmp_path / "data"
    cells(root, data)
    drive(root, data, NoiseFake(FILTER))
    chain = Store(data).chains(FAM)[-1]
    assert chain["outcome"] == "new" and not chain.get("noise")
    set_noise(root, on=True, retest=[chain["id"], "C-9999"])
    before = sorted(p.name for p in (root / "strategies" / FAM).glob("*.yaml"))
    drive(root, data, NoiseFake(FILTER))
    noise = events(data, "NOISE")
    ok = [e for e in noise if e["search"] == chain["id"]]
    assert len(ok) == 1 and ok[0]["ok"] and ok[0]["paths"] == 2 and ok[0]["variant"] == f"{FAM}@v2"
    assert any(e["search"] == "C-9999" and "not retested" in e["why"] for e in noise)
    assert sorted(p.name for p in (root / "strategies" / FAM).glob("*.yaml")) == before
    assert len(Store(data).chains()) == 1
    drive(root, data, NoiseFake(FILTER))                                       # once
    assert len(events(data, "NOISE")) == 2
    from tradelab.evolver.report import evolutions_md
    assert "Noise retest" in evolutions_md(data, now=NOW)
