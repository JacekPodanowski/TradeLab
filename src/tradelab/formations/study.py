"""The event study: does the market move as the formation claims, more than it does anyway?

Per track (symbol x timeframe), on closed bars:
  1. Detection: the formation's `detect` in the strategy engine (spec.detect_doc), inside its session. An
     event is a bar where it is true; a later bar of the same side counts again only after the first one's
     horizon has passed, so the windows never overlap and one move is never counted twice.
  2. The outcome of a bar i is the claim as a trade, in R before costs (study 3, owner 2026-10-06): entry at the
     next bar's open, a STOP_ATR stop and a `move_atr` target (in the formation's `atr` at the event), closed at
     the last bar within the horizon. A bar that touches both the stop and the target is settled on its M1
     minutes, as the backtester settles it (study 4; without M1, and when one minute touches both, the stop);
     a gap through the stop fills at the open. Study 3 counted every such bar as the stop: on M30-H4 bars with a
     target smaller than a bar's range, volatile event bars then lost on both sides, so an event study could
     show a reversal (or hide an edge) that the M1 backtest didn't have. So the outcome is bounded (-1 .. move_atr/STOP_ATR R, a little more on a
     gap) whatever the horizon and timeframe: before it, the outcome was the drift to the horizon's close in the
     bar's ATR, whose noise grew with the horizon (2 days on M15 = 192 bars), so no interval ever got narrow
     enough to reject anything. Costs are the same for the event and its baseline, so they cancel in the excess;
     the mini-backtest (run.py) judges the trade after costs.
       r   = the trade's R;  hit = the target came before the stop (1 or 0)
  3. The baseline: bars of the same track at the same local hour and in the same volatility regime (the ATR's
     tercile among the same hour's bars of the previous REGIME_DAYS trading days: low / mid / high; only what a
     trader knew at that bar, I-013 / tools audit A-12; before 2026-10-01 it was the whole calendar year, a
     look-ahead), in the same direction. Up to
     BASELINE_N of them, sampled with a fixed seed, each traded the same way on the same side: the placebo
     (random entries at the same time of day and volatility). An event's excess = its R - its stratum's mean R.
     Events whose stratum has fewer than MIN_BASE baseline bars are left out (counted).
     Every event is also traded the other way against the other way's baseline (`inv_excess`): the inverse
     claim's own sample. With a bracket (a 1-ATR stop, a target of another size) the inverse is NOT the claim's
     excess negated (study 3 negated it, so a claim that lost on both sides handed its inverse a fake edge).
  4. The events of every track are pooled: the mean excess, its standard error clustered by the event's UTC
     day (analyzer.stats: CR1, Student's t with days - 1 df), and the two-sided p-value.

Nothing after `end` is loaded (data.series), and an event whose horizon doesn't end by then is dropped.
"""
from __future__ import annotations

import math
from bisect import bisect_left, bisect_right, insort
from collections import deque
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
STUDY_V = 4                # 4 (2026-10-06): ties settled on M1, the inverse measured on its own; 3: the outcome is
                           # the bracket trade in R; 2 (I-013): the trailing regime;
                           # a verdict from an older study is tested again
STOP_ATR = 1.0             # the event study's stop, in ATR: 1 R
REGIME_DAYS = 60           # trading days of history a bar's regime is ranked in (the partner's TB-1 #18)
REGIME_MIN = 20            # fewer earlier bars at that hour: no regime yet (the bar is left out)
SIGN = {"long": 1.0, "short": -1.0}


@dataclass
class Events:
    """The events of one track, one row each."""
    track: str
    excess: list = field(default_factory=list)       # r - the baseline's mean r, R
    inv_excess: list = field(default_factory=list)   # the same event traded the other way - that way's baseline, R
    fwd: list = field(default_factory=list)          # the trade's r, R (gross)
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


def regimes(atr: np.ndarray, t: np.ndarray, hour: np.ndarray | None = None, days: int = REGIME_DAYS,
            min_n: int = REGIME_MIN) -> np.ndarray:
    """0/1/2 = the ATR's tercile among the EARLIER bars of the same local hour within the last `days` trading days
    (days x 7/5 calendar days): what a trader knew at that bar, never a later bar (I-013, tools audit A-12; the
    calendar-year tercile before it looked ahead). -1 where the ATR is unknown or fewer than `min_n` earlier bars
    exist. Per hour, because an intraday ATR follows the clock: 15:15 London is always busier than 03:00, so a
    tercile over all hours would mostly measure the time of day, not the regime. `t` must be in time order."""
    out = np.full(len(atr), -1, dtype=np.int64)
    t = np.asarray(t, dtype=np.float64)
    hour = np.zeros(len(atr), dtype=np.int64) if hour is None else np.asarray(hour)
    good = np.isfinite(atr) & (atr > 0)
    span = days * 7 / 5 * 86400
    for h in np.unique(hour[good]):
        win: list[float] = []                                       # the window's ATRs, sorted
        order: deque = deque()                                      # (time, atr) in time order
        for i in np.flatnonzero(good & (hour == h)):
            ti, x = float(t[i]), float(atr[i])
            while order and order[0][0] < ti - span:
                del win[bisect_left(win, order.popleft()[1])]
            if len(win) >= min_n:
                rank = bisect_right(win, x) / len(win)
                out[i] = 0 if rank <= 1 / 3 else (1 if rank <= 2 / 3 else 2)
            insort(win, x)
            order.append((ti, x))
    return out


def study_track(f: dict, symbol: str, tf: str, data: dict[str, BarSeries], start: float,
                m1: np.ndarray | None = None) -> Events:
    """The events of one track and their outcomes. `data` holds every timeframe the detection reads, with
    warm-up bars before `start` (unix seconds): events are counted from `start` on. `m1`: M1 rows (time, open,
    high, low, close, ...) over the same span, to settle a bar that touches both the stop and the target."""
    _, digits, point, pip = synthetic.units(symbol)
    track = Track(detect_doc(f), symbol, tf, point=point, pip=pip, digits=digits)
    track.prepare(data)
    main = data[tf]
    n = len(main)
    ev = Events(f"{symbol}@{tf}", bars=n)
    if n < 3:
        return ev
    ct, close, high, low, opn = main.close_time, main.close, main.high, main.low, main.open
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

    inside = None
    if m1 is not None and len(m1) and tf != "M1":
        inside = (m1[:, 0], m1[:, 2], m1[:, 3], main.time, main.close_time)

    def outcome(ix: np.ndarray, sgn: float) -> tuple[np.ndarray, np.ndarray]:
        return bracket(ix, sgn, opn, high, low, close, end, atr, move, inside=inside)

    b_long, b_hit_long = outcome(pool, 1.0)
    b_short, b_hit_short = outcome(pool, -1.0)
    base: dict[int, tuple] = {}                     # stratum -> (n, mean r long, mean r short, hit long, hit short)
    for s in strata:
        sel = stratum[pool] == s
        k = int(sel.sum())
        if k:
            base[int(s)] = (k, float(b_long[sel].mean()), float(b_short[sel].mean()),
                            float(b_hit_long[sel].mean()), float(b_hit_short[sel].mean()))

    for trade, ix in raw.items():
        if not len(ix):
            continue
        sgn = SIGN[trade]
        fwd, hit = outcome(ix, sgn)
        other, _ = outcome(ix, -sgn)
        for i, x, h, y in zip(ix, fwd, hit, other):
            b = base.get(int(stratum[i]))
            if b is None or b[0] < MIN_BASE:
                ev.no_base += 1
                continue
            ev.excess.append(float(x - (b[1] if sgn > 0 else b[2])))
            ev.inv_excess.append(float(y - (b[2] if sgn > 0 else b[1])))
            ev.fwd.append(float(x))
            ev.hit.append(float(h))
            ev.base_hit.append(b[3] if sgn > 0 else b[4])
            ev.day.append(int(ct[i] // 86400))
            ev.time.append(float(ct[i]))
            ev.side.append(trade)
            ev.regime.append(REGIMES[int(reg[i])])
    return ev


def bracket(ix: np.ndarray, sgn: float, opn, high, low, close, end, atr, move: float,
            stop_atr: float = STOP_ATR, inside=None) -> tuple[np.ndarray, np.ndarray]:
    """(R, target hit) of the trade entered at bar i+1's open for every i in `ix`, on side `sgn` (+1 long, -1
    short): a `stop_atr` x atr[i] stop, a `move` x atr[i] target, closed at close[end[i]]. A bar touching both is
    settled on its M1 minutes when `inside` = (m1 time, m1 high, m1 low, bar open time, bar close time) is given:
    the target only when a minute reaches it before any minute reaches the stop; otherwise (or without M1) the
    stop. A bar opening beyond the stop fills at its open."""
    r = np.zeros(len(ix), dtype=np.float64)
    hit = np.zeros(len(ix), dtype=np.float64)
    for k, i in enumerate(ix):
        a, b = int(i) + 1, int(end[i]) + 1
        entry, risk = float(opn[a]), stop_atr * float(atr[i])
        if sgn > 0:
            stop, tgt = entry - risk, entry + move * float(atr[i])
            s_at = np.flatnonzero(low[a:b] <= stop)
            t_at = np.flatnonzero(high[a:b] >= tgt)
        else:
            stop, tgt = entry + risk, entry - move * float(atr[i])
            s_at = np.flatnonzero(high[a:b] >= stop)
            t_at = np.flatnonzero(low[a:b] <= tgt)
        s0 = int(s_at[0]) if len(s_at) else None
        t0 = int(t_at[0]) if len(t_at) else None
        if s0 is not None and s0 == t0 and inside is not None and _target_first(inside, a + s0, sgn, stop, tgt):
            s0 = None                                               # its minutes reached the target first
        if s0 is not None and (t0 is None or s0 <= t0):
            o = float(opn[a + s0])
            px = min(o, stop) if sgn > 0 else max(o, stop)          # a gap through the stop fills at the open
            if s0 == 0:
                px = stop                                           # the entry bar's own open is the entry
        elif t0 is not None:
            px, hit[k] = tgt, 1.0
        else:
            px = float(close[b - 1])
        r[k] = sgn * (px - entry) / risk
    return r, hit


def _target_first(inside, j: int, sgn: float, stop: float, tgt: float) -> bool:
    """In bar j, did an M1 minute reach the target before any minute reached the stop? (A minute reaching both:
    the stop.) No minutes for the bar: False (the stop, as without M1)."""
    mt, mh, ml, bt, bc = inside
    a, b = bisect_left(mt, float(bt[j])), bisect_left(mt, float(bc[j]))
    if b <= a:
        return False
    hi, lo = mh[a:b], ml[a:b]
    s_at = np.flatnonzero(lo <= stop if sgn > 0 else hi >= stop)
    t_at = np.flatnonzero(hi >= tgt if sgn > 0 else lo <= tgt)
    return len(t_at) > 0 and (len(s_at) == 0 or t_at[0] < s_at[0])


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
