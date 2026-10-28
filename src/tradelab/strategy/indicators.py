"""Built-in indicators (STRATEGY_FORMAT.md §3.5). Each one takes a BarSeries and returns {output: float64 array}.

Rules: a value at bar i uses bars 0..i only (tests/unit/test_strategy_engine.py checks this for every
indicator), NaN until enough bars exist, booleans as 1.0 / 0.0.
"""
from __future__ import annotations

from bisect import bisect_left, bisect_right

import csv
import math
from datetime import date, datetime, timezone as _tz
from pathlib import Path

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

from ..broker.base import TF_MINUTES
from ..paths import repo_root
from .series import BarSeries, parse_hm

NAN = np.nan


# ---------------- building blocks ----------------
def source(s: BarSeries, name: str = "close") -> np.ndarray:
    if name in ("open", "high", "low", "close", "volume", "spread"):
        return getattr(s, name)
    if name == "hl2":
        return (s.high + s.low) / 2
    if name == "hlc3":
        return (s.high + s.low + s.close) / 3
    if name == "ohlc4":
        return (s.open + s.high + s.low + s.close) / 4
    raise ValueError(f"unknown source {name!r} (open high low close volume spread hl2 hlc3 ohlc4)")


def _window(x: np.ndarray, n: int, fn) -> np.ndarray:
    out = np.full(len(x), NAN)
    if n <= len(x):
        out[n - 1:] = fn(sliding_window_view(x, n), axis=1)
    return out


def sma_(x, n):
    return _window(x, n, np.mean)


def highest_(x, n):
    return _window(x, n, np.max)


def lowest_(x, n):
    return _window(x, n, np.min)


def stdev_(x, n):
    return _window(x, n, np.std)


def ema_(x, n, alpha=None):
    """EMA seeded with the SMA of the first n valid values (NaNs at the start are skipped)."""
    out = np.full(len(x), NAN)
    a = 2.0 / (n + 1) if alpha is None else alpha
    valid = np.flatnonzero(~np.isnan(x))
    if len(valid) < n:
        return out
    s0 = valid[0]
    if s0 + n > len(x):
        return out
    v = float(np.mean(x[s0:s0 + n]))
    o, xs = out.tolist(), x.tolist()                   # plain floats: the same doubles, no numpy scalar a bar
    o[s0 + n - 1] = v
    for i in range(s0 + n, len(xs)):
        xi = xs[i]
        if xi == xi:                                   # not NaN
            v = v + a * (xi - v)
        o[i] = v
    return np.array(o, dtype=np.float64)


def rma_(x, n):
    """Wilder's smoothing (alpha = 1/n)."""
    return ema_(x, n, alpha=1.0 / n)


def wma_(x, n):
    w = np.arange(1, n + 1, dtype=np.float64)
    return _window(x, n, lambda v, axis: v @ w / w.sum())


def true_range(s: BarSeries) -> np.ndarray:
    pc = np.concatenate(([NAN], s.close[:-1]))
    tr = np.fmax(s.high - s.low, np.fmax(np.abs(s.high - pc), np.abs(s.low - pc)))
    if len(tr):
        tr[0] = s.high[0] - s.low[0]
    return tr


def _int(v, name) -> int:
    f = float(v)
    if f != int(f) or f < 1:
        raise ValueError(f"{name} must be a whole number >= 1, not {v!r}")
    return int(f)


# ---------------- the library ----------------
def sma(s, source="close", length=20):
    return {"value": sma_(globals()["source"](s, source), _int(length, "length"))}


def ema(s, source="close", length=20):
    return {"value": ema_(globals()["source"](s, source), _int(length, "length"))}


def wma(s, source="close", length=20):
    return {"value": wma_(globals()["source"](s, source), _int(length, "length"))}


def rsi(s, source="close", length=14):
    """Wilder's RSI: the first value is at bar `length` (it needs `length` price changes)."""
    n = _int(length, "length")
    x = globals()["source"](s, source)
    d = np.diff(x, prepend=NAN)
    gain, loss = np.where(d > 0, d, 0.0), np.where(d < 0, -d, 0.0)
    gain[np.isnan(d)] = loss[np.isnan(d)] = NAN
    up, dn = rma_(gain, n), rma_(loss, n)
    with np.errstate(divide="ignore", invalid="ignore"):
        r = np.where(dn == 0, np.where(up == 0, 50.0, 100.0), 100.0 - 100.0 / (1.0 + up / dn))
    r[np.isnan(up) | np.isnan(dn)] = NAN
    return {"value": r}


def atr(s, length=14):
    return {"value": rma_(true_range(s), _int(length, "length"))}


def adx(s, length=14):
    n = _int(length, "length")
    up = np.diff(s.high, prepend=NAN)
    dn = -np.diff(s.low, prepend=NAN)
    pdm = np.where((up > dn) & (up > 0), up, 0.0)
    mdm = np.where((dn > up) & (dn > 0), dn, 0.0)
    tr = true_range(s)
    pdm[0] = mdm[0] = NAN
    tr = tr.copy()
    tr[0] = NAN
    atr_, p, m = rma_(tr, n), rma_(pdm, n), rma_(mdm, n)
    with np.errstate(divide="ignore", invalid="ignore"):
        pdi = np.where(atr_ > 0, 100 * p / atr_, 0.0)
        mdi = np.where(atr_ > 0, 100 * m / atr_, 0.0)
        dx = np.where(pdi + mdi > 0, 100 * np.abs(pdi - mdi) / (pdi + mdi), 0.0)
    for a in (pdi, mdi, dx):
        a[np.isnan(atr_)] = NAN
    return {"adx": rma_(dx, n), "plus_di": pdi, "minus_di": mdi}


def macd(s, fast=12, slow=26, signal=9, source="close"):
    x = globals()["source"](s, source)
    line = ema_(x, _int(fast, "fast")) - ema_(x, _int(slow, "slow"))
    sig = ema_(line, _int(signal, "signal"))
    return {"line": line, "signal": sig, "hist": line - sig}


def stoch(s, k=14, d=3, smooth=3):
    k, d, smooth = _int(k, "k"), _int(d, "d"), _int(smooth, "smooth")
    hh, ll = highest_(s.high, k), lowest_(s.low, k)
    with np.errstate(divide="ignore", invalid="ignore"):
        raw = np.where(hh > ll, 100 * (s.close - ll) / (hh - ll), 50.0)
    raw[np.isnan(hh)] = NAN
    kk = _nan_sma(raw, smooth)
    return {"k": kk, "d": _nan_sma(kk, d)}


def _nan_sma(x, n):
    """SMA over a series that starts with NaNs."""
    out = np.full(len(x), NAN)
    valid = np.flatnonzero(~np.isnan(x))
    if len(valid):
        out[valid[0]:] = sma_(x[valid[0]:], n)
    return out


def stc(s, length=12, fast=26, slow=50, factor=0.5, source="close"):
    """Schaff Trend Cycle (0-100): the MACD line put through two smoothed stochastics (the TradingView / Pine form)."""
    n, f, sl = _int(length, "length"), _int(fast, "fast"), _int(slow, "slow")
    x = globals()["source"](s, source)
    line = ema_(x, f) - ema_(x, sl)

    def stage(v):
        lo, hi = _nan_window(v, n, np.min), _nan_window(v, n, np.max)
        out, prev_raw, prev = [NAN] * len(v), 0.0, NAN
        for i in range(len(v)):
            if lo[i] != lo[i]:
                continue
            rng = hi[i] - lo[i]
            raw = (v[i] - lo[i]) / rng * 100 if rng > 0 else prev_raw
            prev = raw if prev != prev else prev + float(factor) * (raw - prev)
            out[i], prev_raw = prev, raw
        return np.array(out, dtype=np.float64)

    return {"value": stage(stage(line))}


def _nan_window(x, n, fn):
    """Rolling `fn` over a series that starts with NaNs (NaN until n valid values)."""
    out = np.full(len(x), NAN)
    valid = np.flatnonzero(~np.isnan(x))
    if len(valid):
        out[valid[0]:] = _window(x[valid[0]:], n, fn)
    return out


def bbands(s, length=20, mult=2.0, source="close"):
    n, x = _int(length, "length"), globals()["source"](s, source)
    mid, sd = sma_(x, n), stdev_(x, n)
    up, lo = mid + float(mult) * sd, mid - float(mult) * sd
    return {"upper": up, "mid": mid, "lower": lo, "width": up - lo}


def keltner(s, length=20, mult=1.5):
    n = _int(length, "length")
    mid, a = ema_(s.close, n), rma_(true_range(s), n)
    return {"upper": mid + float(mult) * a, "mid": mid, "lower": mid - float(mult) * a}


def donchian(s, length=20):
    n = _int(length, "length")
    up, lo = highest_(s.high, n), lowest_(s.low, n)
    return {"upper": up, "lower": lo, "mid": (up + lo) / 2}


def supertrend(s, length=10, mult=3.0):
    n, m = _int(length, "length"), float(mult)
    a = rma_(true_range(s), n)
    hl2 = (s.high + s.low) / 2
    ub, lb = hl2 + m * a, hl2 - m * a
    line, dirn = [NAN] * len(s), [NAN] * len(s)
    fu = fl = NAN
    d = 1.0
    a, ub, lb, hl2, close = a.tolist(), ub.tolist(), lb.tolist(), hl2.tolist(), s.close.tolist()
    for i in range(len(s)):
        if a[i] != a[i]:
            continue
        pc = close[i - 1] if i else NAN
        fu = ub[i] if (fu != fu or ub[i] < fu or pc > fu) else fu
        fl = lb[i] if (fl != fl or lb[i] > fl or pc < fl) else fl
        first = i == 0 or dirn[i - 1] != dirn[i - 1]
        if first:
            d = 1.0 if close[i] >= hl2[i] else -1.0
        elif d == 1.0 and close[i] < fl:
            d = -1.0
        elif d == -1.0 and close[i] > fu:
            d = 1.0
        dirn[i], line[i] = d, (fl if d == 1.0 else fu)
    return {"line": np.array(line, dtype=np.float64), "dir": np.array(dirn, dtype=np.float64)}


def squeeze(s, bb_length=20, bb_mult=2.0, kc_length=20, kc_mult=1.5):
    bb, kc = bbands(s, bb_length, bb_mult), keltner(s, kc_length, kc_mult)
    known = ~(np.isnan(bb["upper"]) | np.isnan(kc["upper"]))
    on = np.where(known, ((bb["upper"] < kc["upper"]) & (bb["lower"] > kc["lower"])).astype(np.float64), NAN)
    prev = np.concatenate(([NAN], on[:-1]))
    fired = np.where(known & (prev == prev), ((prev == 1.0) & (on == 0.0)).astype(np.float64), NAN)
    bars_on = [NAN] * len(s)
    c = 0.0
    on_l = on.tolist()
    for i in range(len(s)):
        if on_l[i] != on_l[i]:
            continue
        c = c + 1.0 if on_l[i] == 1.0 else 0.0
        bars_on[i] = c
    return {"on": on, "fired": fired, "bars_on": np.array(bars_on, dtype=np.float64)}


def vwap(s, anchor="00:00", bands=(1, 2), timezone="UTC"):
    lt = s.open_local(timezone)
    a = parse_hm(anchor)
    key = np.floor_divide(lt.day * 1440 + lt.minute - a, 1440)          # the anchored "day" each bar belongs to
    tp = (s.high + s.low + s.close) / 3
    w = s.volume if np.nansum(s.volume) > 0 else np.ones(len(s))
    out_v, out_sd = [NAN] * len(s), [NAN] * len(s)
    cw = cpv = cpv2 = 0.0
    last = None
    key, w, tp = key.tolist(), np.asarray(w, dtype=np.float64).tolist(), tp.tolist()
    for i in range(len(s)):
        if key[i] != last:
            cw = cpv = cpv2 = 0.0
            last = key[i]
        cw += w[i]
        cpv += w[i] * tp[i]
        cpv2 += w[i] * tp[i] * tp[i]
        if cw > 0:
            v = cpv / cw
            out_v[i], out_sd[i] = v, math.sqrt(max(cpv2 / cw - v * v, 0.0))   # IEEE sqrt: the same as np.sqrt
    out_v, out_sd = np.array(out_v, dtype=np.float64), np.array(out_sd, dtype=np.float64)
    res = {"value": out_v}
    for k in (1, 2):
        m = float(list(bands)[k - 1]) if len(list(bands)) >= k else float(k)
        res[f"upper{k}"], res[f"lower{k}"] = out_v + m * out_sd, out_v - m * out_sd
    return res


def session_range(s, start, end=None, minutes=None, timezone="UTC"):
    """The high/low of today's bars between `start` and `end` (local time); complete once `end` has passed."""
    a = parse_hm(start)
    b = parse_hm(end) if end is not None else a + int(float(minutes))
    if b <= a or b > 1440:
        raise ValueError("session_range: end must be after start on the same day (ranges across midnight aren't supported yet)")
    lt = s.open_local(timezone)
    tfm = TF_MINUTES[s.tf]
    close_min = lt.minute + tfm
    names = ("high", "low", "mid", "size", "open", "close", "complete", "just_completed")
    out = {k: [NAN] * len(s) for k in names}
    day, hi, lo, op, cl, done = None, NAN, NAN, NAN, NAN, 0.0
    days, mins, cmin = lt.day.tolist(), lt.minute.tolist(), close_min.tolist()
    sh, sl, so, sc = s.high.tolist(), s.low.tolist(), s.open.tolist(), s.close.tolist()
    o_hi, o_lo, o_mid, o_size, o_op, o_cl, o_cp, o_jc = (out[k] for k in names)
    for i in range(len(s)):
        if days[i] != day:
            day, hi, lo, op, cl, done = days[i], NAN, NAN, NAN, NAN, 0.0
        inside = mins[i] >= a and cmin[i] <= b
        just = 0.0
        if inside:
            hi = sh[i] if hi != hi else max(hi, sh[i])
            lo = sl[i] if lo != lo else min(lo, sl[i])
            op = so[i] if op != op else op
            cl = sc[i]
        if not done and hi == hi and cmin[i] >= b:
            done, just = 1.0, 1.0
        if hi != hi:
            o_cp[i] = o_jc[i] = 0.0
            continue
        o_hi[i], o_lo[i], o_mid[i], o_size[i] = hi, lo, (hi + lo) / 2, hi - lo
        o_op[i], o_cl[i], o_cp[i], o_jc[i] = op, cl, done, just
    return {k: np.array(v, dtype=np.float64) for k, v in out.items()}


def prev_day(s, rollover="00:00", timezone="UTC"):
    """Yesterday's candle, with the day starting at `rollover` local time (17:00 New York = the FX day)."""
    lt = s.open_local(timezone)
    key = np.floor_divide(lt.day * 1440 + lt.minute - parse_hm(rollover), 1440)
    names = ("open", "high", "low", "close", "mid", "range")
    out = {k: [NAN] * len(s) for k in names}
    prev = None
    cur_key, o, h, lo, c = None, NAN, NAN, NAN, NAN
    key, so, sh, sl, sc = key.tolist(), s.open.tolist(), s.high.tolist(), s.low.tolist(), s.close.tolist()
    o_op, o_hi, o_lo, o_cl, o_mid, o_rng = (out[k] for k in names)
    for i in range(len(s)):
        if key[i] != cur_key:
            if cur_key is not None:
                prev = (o, h, lo, c)
            cur_key, o, h, lo, c = key[i], so[i], sh[i], sl[i], sc[i]
        else:
            h, lo, c = max(h, sh[i]), min(lo, sl[i]), sc[i]
        if prev:
            po, ph, pl, pc = prev
            o_op[i], o_hi[i], o_lo[i], o_cl[i] = po, ph, pl, pc
            o_mid[i], o_rng[i] = (ph + pl) / 2, ph - pl
    return {k: np.array(v, dtype=np.float64) for k, v in out.items()}


def price_at(s, time, day_offset=0, field="close", timezone="UTC"):
    """The `field` of the bar that closes at `time` (local), on this day or `day_offset` trading days back.
    A trading day counts only if it had a bar closing at `time`, so the Sunday-evening open or a holiday never
    stands in for "yesterday" (on Monday, day_offset -1 is Friday; tools audit A-18)."""
    t = parse_hm(time)
    off = int(float(day_offset))
    if off > 0:
        raise ValueError("price_at: day_offset must be 0 or negative")
    lt = s.close_local(timezone)
    val = source(s, field)
    hist: list[tuple[int, float]] = []                  # (local day, value) of every day that had the anchor bar
    out = [NAN] * len(s)
    days, mins, vals = lt.day.tolist(), lt.minute.tolist(), np.asarray(val, dtype=np.float64).tolist()
    for i in range(len(s)):
        d = int(days[i])
        if mins[i] == t:
            if hist and hist[-1][0] == d:
                hist[-1] = (d, vals[i])
            else:
                hist.append((d, vals[i]))
        today = bool(hist) and hist[-1][0] == d
        if off == 0:
            out[i] = hist[-1][1] if today and mins[i] >= t else NAN
        else:
            k = len(hist) - (1 if today else 0) + off  # `off` days before the last day ending before today
            out[i] = hist[k][1] if k >= 0 else NAN
    return {"value": np.array(out, dtype=np.float64)}


def tod_mean(s, source="volume", days=20, timezone="UTC"):
    """The mean of `source` at this bar's time of day (its local open minute) over the last `days` earlier days
    that had a bar at that minute; today's bar is not in it. NaN until `days` such days exist. "Is the volume
    quiet for this time of day?" = `volume < 0.6 * tvol` (the JPN225 Quiet Drift EA, free inbox 2026-10-06)."""
    n = _int(days, "days")
    lt = s.open_local(timezone)
    val = np.asarray(globals()["source"](s, source), dtype=np.float64).tolist()
    hist: dict[int, list[float]] = {}                   # minute of day -> the last n values (earlier days)
    last_day: dict[int, int] = {}
    out = [NAN] * len(s)
    for i, (d, m) in enumerate(zip(lt.day.tolist(), lt.minute.tolist())):
        h = hist.setdefault(m, [])
        if len(h) == n:
            out[i] = sum(h) / n
        if val[i] == val[i]:
            if last_day.get(m) == d and h:              # a second bar at this minute on one day: keep the last
                h[-1] = val[i]
            else:
                h.append(val[i])
                last_day[m] = d
                if len(h) > n:
                    del h[0]
    return {"value": np.array(out, dtype=np.float64)}


def stdev(s, source="close", length=20):
    return {"value": stdev_(globals()["source"](s, source), _int(length, "length"))}


def zscore(s, source="close", length=20):
    x = globals()["source"](s, source)
    n = _int(length, "length")
    m, sd = sma_(x, n), stdev_(x, n)
    with np.errstate(divide="ignore", invalid="ignore"):
        z = np.where(sd > 0, (x - m) / sd, 0.0)
    z[np.isnan(sd)] = NAN
    return {"value": z}


def roc(s, source="close", length=12):
    x = globals()["source"](s, source)
    n = _int(length, "length")
    p = np.concatenate((np.full(n, NAN), x[:-n])) if n < len(x) else np.full(len(x), NAN)
    with np.errstate(divide="ignore", invalid="ignore"):
        return {"value": 100.0 * (x / p - 1.0)}


def highest(s, source="high", length=20):
    return {"value": highest_(globals()["source"](s, source), _int(length, "length"))}


def lowest(s, source="low", length=20):
    return {"value": lowest_(globals()["source"](s, source), _int(length, "length"))}


# ---------------- the free agents' indicators (T-153, 2026-10-22; formulas as TA-Lib's, BSD-3) ----------------
def _sum_(x, n):
    return _window(x, n, np.sum)


def _prev(x: np.ndarray) -> np.ndarray:
    return np.concatenate(([NAN], x[:-1]))


def aroon(s, length=25):
    """Chande's Aroon over the last length + 1 bars (TA-Lib's window): up = 100 * (length - bars since the highest
    high) / length, down the same from the lowest low (a tie counts the latest bar); osc = up - down."""
    n = _int(length, "length")
    up, down = np.full(len(s.close), NAN), np.full(len(s.close), NAN)
    if n < len(s.close):
        since_h = np.argmax(sliding_window_view(s.high, n + 1)[:, ::-1], axis=1)
        since_l = np.argmin(sliding_window_view(s.low, n + 1)[:, ::-1], axis=1)
        up[n:] = 100.0 * (n - since_h) / n
        down[n:] = 100.0 * (n - since_l) / n
    return {"up": up, "down": down, "osc": up - down}


def willr(s, length=14):
    """Williams %R: 0 at the top of the last `length` bars' range, -100 at its bottom (-50 when the range is flat)."""
    n = _int(length, "length")
    hh, ll = highest_(s.high, n), lowest_(s.low, n)
    with np.errstate(divide="ignore", invalid="ignore"):
        r = np.where(hh > ll, -100.0 * (hh - s.close) / (hh - ll), -50.0)
    r[np.isnan(hh)] = NAN
    return {"value": r}


def vortex(s, length=14):
    """Botes & Siepman's Vortex: plus = sum |high - the previous low| / sum true range over `length` bars, minus
    the same from |low - the previous high|; the first value at bar `length` (it needs a previous bar)."""
    n = _int(length, "length")
    tr = true_range(s)
    tr[:1] = NAN
    vmp, vmm = np.abs(s.high - _prev(s.low)), np.abs(s.low - _prev(s.high))
    st = _sum_(tr, n)
    with np.errstate(divide="ignore", invalid="ignore"):
        plus = np.where(st > 0, _sum_(vmp, n) / st, NAN)
        minus = np.where(st > 0, _sum_(vmm, n) / st, NAN)
    return {"plus": plus, "minus": minus}


def chop(s, length=14):
    """Dreiss's Choppiness Index: 100 * log10(sum true range / (highest high - lowest low)) / log10(length) over the
    last `length` bars; near 100 a range, near 0 a trend (the usual lines 61.8 and 38.2); unknown when flat."""
    n = _int(length, "length")
    if n < 2:
        raise ValueError(f"length must be >= 2 for chop, not {length!r}")
    rng = highest_(s.high, n) - lowest_(s.low, n)
    with np.errstate(divide="ignore", invalid="ignore"):
        return {"value": np.where(rng > 0, 100.0 * np.log10(_sum_(true_range(s), n) / rng) / math.log10(n), NAN)}


def kama(s, source="close", length=10, fast=2, slow=30):
    """Kaufman's adaptive moving average. er = |x - x `length` bars back| / the sum of the `length` bar-to-bar moves
    (1 when there were none, as TA-Lib); each bar moves (er * (2/(fast+1) - 2/(slow+1)) + 2/(slow+1))^2 of the way
    to x, from x at bar length - 1 (TA-Lib's seed, so its values agree from the first one)."""
    n, f, sl = _int(length, "length"), _int(fast, "fast"), _int(slow, "slow")
    x = globals()["source"](s, source)
    out, er = np.full(len(x), NAN), np.full(len(x), NAN)
    if n >= len(x):
        return {"value": out, "er": er}
    move = _sum_(np.abs(np.diff(x, prepend=NAN)), n)
    change = np.abs(x - np.concatenate((np.full(n, NAN), x[:-n])))
    with np.errstate(divide="ignore", invalid="ignore"):
        er[n:] = np.where(move[n:] > 0, np.minimum(change[n:] / move[n:], 1.0), 1.0)
    fs, ss = 2.0 / (f + 1), 2.0 / (sl + 1)
    sc = ((er * (fs - ss) + ss) ** 2).tolist()
    o, xs = out.tolist(), x.tolist()
    v = xs[n - 1]
    for i in range(n, len(xs)):
        v = v + sc[i] * (xs[i] - v)
        o[i] = v
    return {"value": np.array(o, dtype=np.float64), "er": er}


def pgo(s, length=14):
    """Mark Johnson's Pretty Good Oscillator: (close - SMA(close, length)) / EMA(ATR(length), length), the close's
    distance from its mean in smoothed ATRs (the published rule: long above +3, short below -3)."""
    n = _int(length, "length")
    a = ema_(rma_(true_range(s), n), n)
    with np.errstate(divide="ignore", invalid="ignore"):
        v = np.where(a > 0, (s.close - sma_(s.close, n)) / a, 0.0)
    v[np.isnan(a)] = NAN
    return {"value": v}


# ---------------- levels and market structure (PLAN direction 1 and 3, 2026-10-06) ----------------
def pivots(s: BarSeries, left: int, right: int) -> tuple[np.ndarray, np.ndarray]:
    """Swing highs and lows at the bar they happen (NaN elsewhere): a high above the `left` bars before it and
    not below the `right` bars after it (a low mirrored). It is only KNOWN `right` bars later: callers read a
    pivot at bar j from bar j + right on, never before."""
    n = len(s)
    ph, pl = np.full(n, NAN), np.full(n, NAN)
    if n < left + right + 1:
        return ph, pl
    j = np.arange(left, n - right)
    hl = sliding_window_view(s.high, left)[: n - left - right].max(axis=1) if left else np.full(len(j), -np.inf)
    hr = sliding_window_view(s.high[left + 1:], right).max(axis=1)[: len(j)] if right else np.full(len(j), -np.inf)
    ll = sliding_window_view(s.low, left)[: n - left - right].min(axis=1) if left else np.full(len(j), np.inf)
    lr = sliding_window_view(s.low[left + 1:], right).min(axis=1)[: len(j)] if right else np.full(len(j), np.inf)
    hi, lo = s.high[j], s.low[j]
    is_h, is_l = (hi > hl) & (hi >= hr), (lo < ll) & (lo <= lr)
    ph[j[is_h]], pl[j[is_l]] = hi[is_h], lo[is_l]
    return ph, pl


def _clusters(p: list[float], tol: float) -> list[tuple[int, int]]:
    """Index ranges [a, b) of the sorted prices `p`: a gap over `tol` splits; a range wider than 2 x tol is split
    again at its largest gap (the one nearest the middle on a tie), so it is the same up and down (the mirror
    test). Plain lists: a window holds a few dozen pivots, where numpy's per-call cost would dominate.
    Prices sit on a tick grid, so equal gaps (and a gap equal to the tolerance) are common: every comparison
    allows `eps`, or float noise would group the same prices differently up and down."""
    if not p:
        return []
    eps = 1e-9 * max(abs(p[0]), abs(p[-1]))
    out, todo, a = [], [], 0
    for i in range(1, len(p)):
        if p[i] - p[i - 1] > tol + eps:
            todo.append((a, i))
            a = i
    todo.append((a, len(p)))
    while todo:
        a, b = todo.pop()
        if b - a < 2 or p[b - 1] - p[a] <= 2 * tol + eps:
            out.append((a, b))
            continue
        top = max(p[i + 1] - p[i] for i in range(a, b - 1))
        mid = (p[a] + p[b - 1]) / 2
        far = {i: abs((p[i] + p[i + 1]) / 2 - mid) for i in range(a, b - 1) if p[i + 1] - p[i] >= top - eps}
        near = min(far.values())
        cuts = [a] + [i + 1 for i in sorted(far) if far[i] <= near + eps] + [b]   # two equally central: cut both
        todo += list(zip(cuts[:-1], cuts[1:]))
    return out


def sr_levels(s, left=5, right=5, lookback=300, tol_atr=0.25, min_touches=1, atr_length=14):
    """Support and resistance from swing pivots (Chung & Bellotti 2021, arXiv 2101.07410: a level's touches
    and age). The pivots (highs and lows alike) known at bar i and born in its last `lookback` bars are grouped
    by price into zones (`_clusters`, tolerance tol_atr x the simple-average true range); each zone is a level:
    its price the mean of its pivots, its touches the number of pivots, its age the bars since its first one.
    A level below the close is support, above it resistance (a broken level changes role by itself; one exactly
    at the close is neither). Outputs
    the nearest support and resistance with at least `min_touches`, their touches and age, and how many such
    levels there are. Memory is finite (the window and an SMA of the true range): once `lookback + left` bars
    exist a value doesn't depend on where the data starts, and it is NaN before that."""
    left, right, lookback, k = _int(left, "left"), _int(right, "right"), _int(lookback, "lookback"), _int(atr_length, "atr_length")
    if right >= lookback:
        raise ValueError("sr_levels: right must be below lookback")
    tol_atr, min_t = float(tol_atr), float(min_touches)
    n = len(s)
    names = ("support", "resistance", "support_touches", "resistance_touches", "support_age", "resistance_age", "count")
    out = {o: np.full(n, NAN) for o in names}
    ph, pl = pivots(s, left, right)
    pj = np.concatenate((np.flatnonzero(~np.isnan(ph)), np.flatnonzero(~np.isnan(pl))))
    pp = np.concatenate((ph[~np.isnan(ph)], pl[~np.isnan(pl)]))
    order = np.argsort(pj, kind="stable")
    pj, pp = pj[order], pp[order]
    rng = sma_(true_range(s), k)
    start = lookback + left - 1                                   # the first bar with a whole window behind it
    if start >= n:
        return out
    changes = np.unique(np.concatenate(([start], pj + right, pj + lookback)))
    changes = changes[(changes >= start) & (changes < n)]
    bounds = np.append(changes, n).tolist()
    pj_l, pp_l, close, ends = pj.tolist(), pp.tolist(), s.close.tolist(), (pj + right).tolist()
    cols = {o: [NAN] * n for o in names}
    sup, res, sut, ret, sua, rea, cnt = (cols[o] for o in names)
    for a, b in zip(bounds[:-1], bounds[1:]):
        if rng[a] != rng[a]:
            continue
        lo, hi = bisect_right(pj_l, a - lookback), bisect_right(ends, a)
        win = sorted(zip(pp_l[lo:hi], pj_l[lo:hi]))
        p = [x[0] for x in win]
        lv = [(sum(p[u:v]) / (v - u), float(v - u), min(x[1] for x in win[u:v]))
              for u, v in _clusters(p, tol_atr * rng[a]) if v - u >= min_t]
        lv.sort()
        price = [x[0] for x in lv]
        for i in range(a, b):
            cnt[i] = float(len(lv))
            eps = 1e-9 * abs(close[i])                            # a level AT the close is neither side
            k, h = bisect_left(price, close[i] - eps), bisect_right(price, close[i] + eps)
            if k:
                sup[i], sut[i], sua[i] = lv[k - 1][0], lv[k - 1][1], float(i - lv[k - 1][2])
            if h < len(lv):
                res[i], ret[i], rea[i] = lv[h][0], lv[h][1], float(i - lv[h][2])
    out = {o: np.array(cols[o], dtype=np.float64) for o in names}
    return out


def structure(s, swing=5):
    """The market-structure trend (higher highs and lows): swing pivots of `swing` bars on each side, known
    `swing` bars after they happen. A close beyond the last swing high is a break of structure up (`bos` +1,
    each swing point breaks once), beyond the last swing low one down (-1); `dir` is the direction of the last
    break (NaN before the first), `bars` the bars since it turned. `swing` = +1 when the last two swing highs and
    lows both rose, -1 when both fell, 0 when mixed. `last_high` / `last_low`: the last swing points (where a
    long's stop goes). Small and big trends are the same detector on different timeframes (`tfs: [M15, H4, D1]`)."""
    w = _int(swing, "swing")
    n = len(s)
    names = ("dir", "bos", "bars", "swing", "last_high", "last_low")
    out = {o: [NAN] * n for o in names}
    ph, pl = pivots(s, w, w)
    ph, pl = ph.tolist(), pl.tolist()                             # plain floats: the same doubles, faster a bar
    h1 = h2 = l1 = l2 = NAN
    hb = lb = True                                                # nothing to break yet
    d, since = NAN, 0.0
    c = s.close.tolist()
    for i in range(n):
        j = i - w
        if j >= 0:
            if ph[j] == ph[j]:
                h1, h2, hb = h2, ph[j], False
            if pl[j] == pl[j]:
                l1, l2, lb = l2, pl[j], False
        up = not hb and c[i] > h2
        dn = not lb and c[i] < l2
        bos = 0.0
        if up and dn:                                             # both at once (a swing low above the swing high)
            hb = lb = True
        elif up:
            hb, bos = True, 1.0
        elif dn:
            lb, bos = True, -1.0
        if bos and bos != d:
            d, since = bos, 0.0
        elif d == d:
            since += 1.0
        out["dir"][i], out["bos"][i], out["bars"][i] = d, (bos if j >= 0 else NAN), (since if d == d else NAN)
        out["last_high"][i], out["last_low"][i] = h2, l2
        if h1 == h1 and l1 == l1:
            out["swing"][i] = 1.0 if (h2 > h1 and l2 > l1) else -1.0 if (h2 < h1 and l2 < l1) else 0.0
    return {o: np.array(v, dtype=np.float64) for o, v in out.items()}


def td(s, lookback=4, setup=9, countdown=13, cd_lookback=2):
    """DeMark's TD Sequential counts (2026-10-15: 7 harvested drafts asked for them). The setup: closes in a row
    below the close `lookback` bars earlier (`buy_setup`, the count so far, 0 when broken) or above it
    (`sell_setup`); `setup` is the same signed (+ sell, - buy). A setup completes on its `setup`-th bar (9) and
    starts its countdown: from that bar on, every close at or below the low `cd_lookback` bars earlier counts
    (`buy_countdown`; a sell one: at or above the high), not in a row, up to `countdown` (13, its completing
    bar); the bar after it is 0 again. A newer setup of the same side starts the countdown over (recycle); a
    completed opposite setup cancels it. NaN until `lookback` bars are there. Exactly mirror-symmetric."""
    lb, n_set, n_cd, cl = _int(lookback, "lookback"), _int(setup, "setup"), _int(countdown, "countdown"), \
        _int(cd_lookback, "cd_lookback")
    n = len(s)
    names = ("setup", "buy_setup", "sell_setup", "buy_countdown", "sell_countdown")
    out = {o: [NAN] * n for o in names}
    c, hi, lo = s.close.tolist(), s.high.tolist(), s.low.tolist()
    bs = ss = 0
    bc = sc = -1                                                  # -1: no countdown running
    for i in range(n):
        if i < lb:
            continue
        bs = bs + 1 if c[i] < c[i - lb] else 0
        ss = ss + 1 if c[i] > c[i - lb] else 0
        if bs == n_set:                                           # a buy setup completes: its countdown (re)starts
            bc, sc = 0, -1
        if ss == n_set:
            sc, bc = 0, -1
        if bc >= 0 and i >= cl and c[i] <= lo[i - cl]:
            bc += 1
        if sc >= 0 and i >= cl and c[i] >= hi[i - cl]:
            sc += 1
        out["buy_setup"][i], out["sell_setup"][i] = float(bs), float(ss)
        out["setup"][i] = float(ss) if ss else -float(bs)
        out["buy_countdown"][i], out["sell_countdown"][i] = float(max(bc, 0)), float(max(sc, 0))
        if bc >= n_cd:
            bc = -1
        if sc >= n_cd:
            sc = -1
    return {o: np.array(v, dtype=np.float64) for o, v in out.items()}


# ---------------- shapes found by the discovery scan (PLAN direction 8) ----------------
def shape_paths_(close: np.ndarray, a: np.ndarray, n: int, clip: float) -> np.ndarray:
    """Row t = (close[t-n+1 .. t-1] - close[t]) / a[t], clipped to +-clip; NaN where the path or the ATR isn't
    there yet. The one definition of a path: formations/discover.py clusters these rows, `shape` measures them."""
    close, a = np.asarray(close, dtype=np.float64), np.asarray(a, dtype=np.float64)
    out = np.full((len(close), n - 1), NAN)
    if len(close) < n:
        return out
    win = sliding_window_view(close, n)                          # row j = close[j .. j+n-1], ending at j+n-1
    end = np.arange(n - 1, len(close))
    with np.errstate(divide="ignore", invalid="ignore"):
        x = (win[:, :-1] - close[end, None]) / a[end, None]
    x[~(a[end] > 0)] = NAN
    out[end] = np.clip(x, -clip, clip)
    return out


def shape(s, centroid, atr_length=14, clip=8.0):
    """How far the last len(centroid) closes are from a shape: each close as (close - the current close) / ATR,
    clipped to +-clip, oldest first, against `centroid` (the same points; its last one, the current close, is 0).
    The value is the Euclidean distance over the points before the current close, the scan's own distance, so
    `shape <= radius` is a discovered candidate's detection. Known when the bar closes."""
    c = [float(v) for v in centroid]
    if len(c) < 3:
        raise ValueError("shape: centroid needs at least 3 points (oldest first, the last one 0)")
    x = shape_paths_(s.close, rma_(true_range(s), _int(atr_length, "atr_length")), len(c), float(clip))
    return {"value": np.sqrt(((x - np.array(c[:-1])) ** 2).sum(axis=1))}


# ---------------- the crowd's mood (K-mass-003, 2026-10-13) ----------------
MOOD_CSV = Path("results") / "data" / "sentiment.csv"     # one row a day, written by the Lab (research/sentiment.py)
MOOD_FIELDS = ("fear_greed", "sp500", "sp500_ma125", "strength", "breadth", "put_call", "vix", "vix_ma50",
               "safe_haven", "junk_spread", "crypto")
_MOOD: dict = {}


def daily_table(path: Path, fields, cache: dict) -> dict[str, tuple[np.ndarray, np.ndarray]]:
    """field -> (the row's day at 00:00 UTC as unix seconds, its value), the days that have a value, oldest first,
    from a Lab-written CSV with a `date` column. Read once per file version (path, mtime, size) into `cache`; no file
    (the Trader's image has no results/) = {}."""
    p = Path(path)
    try:
        st = p.stat()
    except OSError:
        return {}
    key = (str(p), st.st_mtime_ns, st.st_size)
    if cache.get("key") != key:
        cols: dict[str, dict[float, float]] = {f: {} for f in fields}
        with open(p, newline="", encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                try:
                    d = date.fromisoformat((row.get("date") or "").strip())
                except ValueError:
                    continue
                t = datetime(d.year, d.month, d.day, tzinfo=_tz.utc).timestamp()
                for f in fields:
                    try:
                        v = float(row.get(f) or "")
                    except ValueError:
                        continue
                    if math.isfinite(v):
                        cols[f][t] = v
        table = {}
        for f, kv in cols.items():
            if kv:
                ts = sorted(kv)
                table[f] = (np.array(ts, dtype=np.float64), np.array([kv[t] for t in ts], dtype=np.float64))
        cache.clear()
        cache.update(key=key, table=table)
    return cache["table"]


def mood_table(path: Path | None = None) -> dict[str, tuple[np.ndarray, np.ndarray]]:
    """results/data/sentiment.csv as a daily_table."""
    return daily_table(Path(path) if path is not None else repo_root() / MOOD_CSV, MOOD_FIELDS, _MOOD)


def _daily_as_of(s, col, lag, max_age, fn: str) -> np.ndarray:
    """A daily reading as of each bar's close: a day's value counts from `lag` days after its 00:00 UTC, NaN when
    none is that recent within `max_age` days (or `col` is None)."""
    lag_d, age_d = float(lag), float(max_age)
    if lag_d < 1:
        raise ValueError(f"{fn}: lag must be at least 1 day (a day's reading isn't final before its US close)")
    if age_d <= 0:
        raise ValueError(f"{fn}: max_age must be above 0 days")
    out = np.full(len(s), NAN)
    if col is None or not len(s):
        return out
    avail = col[0] + lag_d * 86400.0
    ct = s.close_time
    idx = np.searchsorted(avail, ct, side="right") - 1
    ok = idx >= 0
    j = np.clip(idx, 0, None)
    ok &= ct - avail[j] <= age_d * 86400.0
    out[ok] = col[1][j[ok]]
    return out


def sentiment(s, field="fear_greed", lag=1, max_age=5):
    """The crowd's mood: CNN's Fear & Greed Index (0-100: below 25 extreme fear, above 75 extreme greed), one of its
    indicators' raw values, or the crypto Fear & Greed Index, as of this bar's close (results/data/sentiment.csv).
    Point in time: a day's reading counts from `lag` days after that day's 00:00 UTC (lag 1 = the next UTC midnight,
    after the US close), never earlier. NaN when no reading is that recent within `max_age` days (no file, before the
    history, a gap); on the Trader, which has no results/, it is always NaN, so a condition on it is never true."""
    if field not in MOOD_FIELDS:
        raise ValueError(f"sentiment: unknown field {field!r} ({' '.join(MOOD_FIELDS)})")
    return {"value": _daily_as_of(s, mood_table().get(field), lag, max_age, "sentiment")}


# ---------------- the volatility indexes (I-029, T-153 part b, 2026-10-28) ----------------
VIX_CSV = Path("results") / "data" / "vix.csv"            # one row a US trading day, written by the Lab (research/vix.py)
VIX_FIELDS = ("vix", "vix3m", "vxn", "gvz", "ovx")
_VIX: dict = {}


def vix_table(path: Path | None = None) -> dict[str, tuple[np.ndarray, np.ndarray]]:
    """results/data/vix.csv as a daily_table."""
    return daily_table(Path(path) if path is not None else repo_root() / VIX_CSV, VIX_FIELDS, _VIX)


def vix(s, field="vix", lag=1, max_age=5):
    """Cboe's volatility indexes, the daily close as of this bar's close (results/data/vix.csv, from Cboe's own
    files): `vix` (the S&P 500's 30-day implied volatility, from 1990), `vix3m` (its 3-month one), `vxn` (Nasdaq-100),
    `gvz` (gold) and `ovx` (crude oil), these four from 2009. Point in time like `sentiment`: a
    day's close counts from `lag` days after its 00:00 UTC (lag 1 = the next UTC midnight, after the 16:15 New York
    close); NaN when no close is that recent within `max_age` days (no file, before the series starts, a gap). The
    Trader has no results/, so there it is always NaN and a condition on it is never true."""
    if field not in VIX_FIELDS:
        raise ValueError(f"vix: unknown field {field!r} ({' '.join(VIX_FIELDS)})")
    return {"value": _daily_as_of(s, vix_table().get(field), lag, max_age, "vix")}


# name -> (function, outputs, time-based: reads `timezone`)
LIBRARY = {
    "sma": (sma, ["value"], False), "ema": (ema, ["value"], False), "wma": (wma, ["value"], False),
    "rsi": (rsi, ["value"], False), "atr": (atr, ["value"], False),
    "adx": (adx, ["adx", "plus_di", "minus_di"], False),
    "macd": (macd, ["line", "signal", "hist"], False), "stoch": (stoch, ["k", "d"], False),
    "stc": (stc, ["value"], False),
    "bbands": (bbands, ["upper", "mid", "lower", "width"], False),
    "keltner": (keltner, ["upper", "mid", "lower"], False), "donchian": (donchian, ["upper", "lower", "mid"], False),
    "supertrend": (supertrend, ["line", "dir"], False), "squeeze": (squeeze, ["on", "fired", "bars_on"], False),
    "vwap": (vwap, ["value", "upper1", "lower1", "upper2", "lower2"], True),
    "session_range": (session_range, ["high", "low", "mid", "size", "open", "close", "complete", "just_completed"], True),
    "prev_day": (prev_day, ["open", "high", "low", "close", "mid", "range"], True),
    "price_at": (price_at, ["value"], True), "tod_mean": (tod_mean, ["value"], True),
    "stdev": (stdev, ["value"], False), "zscore": (zscore, ["value"], False), "roc": (roc, ["value"], False),
    "highest": (highest, ["value"], False), "lowest": (lowest, ["value"], False),
    "aroon": (aroon, ["up", "down", "osc"], False), "willr": (willr, ["value"], False),
    "vortex": (vortex, ["plus", "minus"], False), "chop": (chop, ["value"], False),
    "kama": (kama, ["value", "er"], False), "pgo": (pgo, ["value"], False),
    "sr_levels": (sr_levels, ["support", "resistance", "support_touches", "resistance_touches", "support_age",
                              "resistance_age", "count"], False),
    "structure": (structure, ["dir", "bos", "bars", "swing", "last_high", "last_low"], False),
    "shape": (shape, ["value"], False),
    "td": (td, ["setup", "buy_setup", "sell_setup", "buy_countdown", "sell_countdown"], False),
    "sentiment": (sentiment, ["value"], False), "vix": (vix, ["value"], False),
}
RESERVED = {"model": "ML model indicators (fn: model) are reserved for a later version"}
# the longest look-back each indicator needs, in bars, for `requirements` and warm-up
WARMUP_KEYS = ("length", "slow", "k", "bb_length", "kc_length")
# indicators whose warm-up isn't ~10 x a length: the exact bars they need (args already resolved)
WARMUP_BARS = {
    "sr_levels": lambda a: sum(int(float(a.get(k, d))) for k, d in (("lookback", 300), ("left", 5), ("atr_length", 14))),
    "structure": lambda a: 40 * int(float(a.get("swing", 5))),          # a few swings and a break on each side
    "shape": lambda a: 10 * int(float(a.get("atr_length", 14))) + len(a.get("centroid") or []),   # the ATR settled
    "td": lambda a: 10 * (int(float(a.get("setup", 9))) + int(float(a.get("countdown", 13)))),   # a setup and a countdown
}
