"""The event study: does the market move as the formation claims, more than it does anyway?

Per track (symbol x timeframe), on closed bars:
  1. Detection: the formation's `detect` in the strategy engine (spec.detect_doc), inside its session. An
     event is a bar where it is true; a later bar of the same side counts again only after the first one's
     horizon has passed, so the windows never overlap and one move is never counted twice.
  2. The outcome of a bar i, in its ATR (the formation's `atr`, at the event), in the claimed direction:
       fwd = the move from close[i] to the close of the last bar within the horizon
       hit = the best price within the horizon reached `move_atr` (1 or 0)
  3. The baseline: bars of the same track at the same local hour and in the same volatility regime (the ATR's
     tercile among the bars of its calendar year at that hour: low / mid / high; tools audit A-12), in the same
     direction. Up to
     BASELINE_N of them, sampled with a fixed seed. An event's excess = its outcome - its stratum's mean.
     Events whose stratum has fewer than MIN_BASE baseline bars are left out (counted).
  4. The events of every track are pooled: the mean excess, its standard error clustered by the event's UTC
     day (analyzer.stats: CR1, Student's t with days - 1 df), and the two-sided p-value.

Nothing after `end` is loaded (data.series), and an event whose horizon doesn't end by then is dropped.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

from ..analyzer.stats import CONF, bh_qvalues, clustered_se, interval, p_two_sided  # noqa: F401 (bh_qvalues: re-exported)
from ..strategy import synthetic
from ..strategy.engine import Track, _full
from ..strategy.expr import truth
from ..strategy.series import BarSeries, parse_duration
from .spec import detect_doc, horizon, trade_sides

BASELINE_N = 20_000        # baseline bars sampled per track
MIN_BASE = 30              # a stratum needs this many baseline bars, or its events are left out
SEED = 20260930
REGIMES = ("low", "mid", "high")
SIGN = {"long": 1.0, "short": -1.0}


@dataclass
class Events:
    """The events of one track, one row each."""
    track: str
    excess: list = field(default_factory=list)       # fwd - baseline fwd, ATR
    fwd: list = field(default_factory=list)
    hit: list = field(default_factory=list)          # 1/0
    base_hit: list = field(default_factory=list)     # the stratum's hit rate
    day: list = field(default_factory=list)          # UTC day number of the event (the cluster)
    time: list = field(default_factory=list)         # the event bar's close, unix seconds
    side: list = field(default_factory=list)         # the traded side
    regime: list = field(default_factory=list)
    signals: int = 0                                 # bars where detect is true (before the no-overlap rule)
    no_base: int = 0                                 # events left out: too few baseline bars in their stratum
    bars: int = 0


def session_mask(track: Track) -> np.ndarray:
    """Track.in_session for every bar at once."""
    lt = track.local
    m = lt.minute.astype(np.int64)
    ok = np.zeros(len(m), dtype=bool)
    for a, b in track.windows:
        if a <= b:
            ok |= ((a <= m) & (m <= b)) | ((m == 0) & (b >= 1440))
        else:
            ok |= (m >= a) | (m <= b)
    return ok & np.isin(lt.weekday, track.days)


def regimes(atr: np.ndarray, t: np.ndarray, hour: np.ndarray | None = None) -> np.ndarray:
    """0/1/2 = the ATR's tercile among the bars of the same UTC calendar year and the same local hour (-1 where
    the ATR is unknown). Per hour, because an intraday ATR follows the clock: 15:15 London is always busier
    than 03:00, so a tercile over all hours would mostly measure the time of day, not the regime."""
    out = np.full(len(atr), -1, dtype=np.int64)
    year = np.asarray(t, dtype=np.int64).astype("datetime64[s]").astype("datetime64[Y]").astype(np.int64)
    hour = np.zeros(len(atr), dtype=np.int64) if hour is None else hour
    good = np.isfinite(atr) & (atr > 0)
    key = year * 24 + hour
    for k in np.unique(key[good]):
        sel = good & (key == k)
        q1, q2 = np.quantile(atr[sel], [1 / 3, 2 / 3])
        out[sel] = np.where(atr[sel] <= q1, 0, np.where(atr[sel] <= q2, 1, 2))
    return out


def study_track(f: dict, symbol: str, tf: str, data: dict[str, BarSeries], start: float) -> Events:
    """The events of one track and their outcomes. `data` holds every timeframe the detection reads, with
    warm-up bars before `start` (unix seconds): events are counted from `start` on."""
    _, digits, point, pip = synthetic.units(symbol)
    track = Track(detect_doc(f), symbol, tf, point=point, pip=pip, digits=digits)
    track.prepare(data)
    main = data[tf]
    n = len(main)
    ev = Events(f"{symbol}@{tf}", bars=n)
    if n < 3:
        return ev
    ct, close, high, low = main.close_time, main.close, main.high, main.low
    atr = np.asarray(track.env.series["atr"], dtype=np.float64)
    dur, hb = horizon(f)
    if dur:
        h = parse_duration(dur) * 60                                # minutes -> seconds
        end = np.searchsorted(ct, ct + h, side="right") - 1
        complete = ct + h <= ct[-1]                                 # the data runs past the horizon
    else:
        end = np.arange(n) + hb
        complete = end < n
    end = np.clip(end, 0, n - 1)
    valid = complete & (end > np.arange(n)) & np.isfinite(atr) & (atr > 0) & (ct >= start)
    hour = (track.local.minute // 60).astype(np.int64)
    reg = regimes(atr, ct, hour)
    stratum = np.where(reg >= 0, hour * 3 + reg, -1)
    valid &= stratum >= 0
    move = float(f["claim"]["move_atr"])
    live = session_mask(track) & track._ready & valid

    raw = {}
    for side, trade in trade_sides(f).items():
        trig = truth(_full(track.env, track.sides[side]["trigger"])) == 1
        idx = np.flatnonzero(trig & live)
        ev.signals += len(idx)
        kept, free = [], -1
        for i in idx:                                               # windows never overlap (per side)
            if i > free:
                kept.append(int(i))
                free = int(end[i])
        raw[trade] = np.asarray(kept, dtype=np.int64)
    if not any(len(v) for v in raw.values()):
        return ev

    # the baseline: bars in the events' strata, sampled
    strata = np.unique(np.concatenate([stratum[v] for v in raw.values() if len(v)]))
    pool = np.flatnonzero(valid & np.isin(stratum, strata))
    if len(pool) > BASELINE_N:
        pool = np.sort(np.random.default_rng(SEED).choice(pool, BASELINE_N, replace=False))

    def outcome(ix: np.ndarray, sgn: float) -> tuple[np.ndarray, np.ndarray]:
        fwd = sgn * (close[end[ix]] - close[ix]) / atr[ix]
        best = np.array([(high[i + 1:end[i] + 1].max() - close[i]) if sgn > 0 else (close[i] - low[i + 1:end[i] + 1].min())
                         for i in ix], dtype=np.float64) / atr[ix] if len(ix) else np.zeros(0)
        return fwd, (best >= move).astype(np.float64)

    b_fwd, b_hit_long = outcome(pool, 1.0)
    _, b_hit_short = outcome(pool, -1.0)
    base: dict[int, tuple[int, float, float, float]] = {}           # stratum -> (n, mean fwd long, hit long, hit short)
    for s in strata:
        sel = stratum[pool] == s
        k = int(sel.sum())
        if k:
            base[int(s)] = (k, float(b_fwd[sel].mean()), float(b_hit_long[sel].mean()), float(b_hit_short[sel].mean()))

    for trade, ix in raw.items():
        if not len(ix):
            continue
        sgn = SIGN[trade]
        fwd, hit = outcome(ix, sgn)
        for i, x, h in zip(ix, fwd, hit):
            b = base.get(int(stratum[i]))
            if b is None or b[0] < MIN_BASE:
                ev.no_base += 1
                continue
            ev.excess.append(float(x - sgn * b[1]))
            ev.fwd.append(float(x))
            ev.hit.append(float(h))
            ev.base_hit.append(b[2] if sgn > 0 else b[3])
            ev.day.append(int(ct[i] // 86400))
            ev.time.append(float(ct[i]))
            ev.side.append(trade)
            ev.regime.append(REGIMES[int(reg[i])])
    return ev


def pooled(xs: list[float], days: list[int]) -> dict:
    """Mean, day-clustered SE, 90% CI and the two-sided p-value of H0: mean = 0."""
    n = len(xs)
    if n == 0:
        return {"n": 0, "days": 0, "mean": None, "se": None, "ci_lo": None, "ci_hi": None, "t": None, "p": None}
    mean = sum(xs) / n
    se, k = clustered_se(xs, days)
    lo, hi = interval(mean, se, k, CONF)
    t = mean / se if se else math.nan
    return {"n": n, "days": k, "mean": mean, "se": se, "ci_lo": lo, "ci_hi": hi,
            "t": None if not math.isfinite(t) else t, "p": p_two_sided(t, k - 1) if se else None}
