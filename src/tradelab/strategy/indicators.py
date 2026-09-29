"""Built-in indicators (STRATEGY_FORMAT.md §3.5). Each one takes a BarSeries and returns {output: float64 array}.

Rules: a value at bar i uses bars 0..i only (tests/unit/test_strategy_engine.py checks this for every
indicator), NaN until enough bars exist, booleans as 1.0 / 0.0.
"""
from __future__ import annotations

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

from ..broker.base import TF_MINUTES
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
    out[s0 + n - 1] = v
    for i in range(s0 + n, len(x)):
        xi = x[i]
        if xi == xi:                                   # not NaN
            v = v + a * (xi - v)
        out[i] = v
    return out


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
    line, dirn = np.full(len(s), NAN), np.full(len(s), NAN)
    fu = fl = NAN
    d = 1.0
    for i in range(len(s)):
        if a[i] != a[i]:
            continue
        pc = s.close[i - 1] if i else NAN
        fu = ub[i] if (fu != fu or ub[i] < fu or pc > fu) else fu
        fl = lb[i] if (fl != fl or lb[i] > fl or pc < fl) else fl
        first = i == 0 or dirn[i - 1] != dirn[i - 1]
        if first:
            d = 1.0 if s.close[i] >= hl2[i] else -1.0
        elif d == 1.0 and s.close[i] < fl:
            d = -1.0
        elif d == -1.0 and s.close[i] > fu:
            d = 1.0
        dirn[i], line[i] = d, (fl if d == 1.0 else fu)
    return {"line": line, "dir": dirn}


def squeeze(s, bb_length=20, bb_mult=2.0, kc_length=20, kc_mult=1.5):
    bb, kc = bbands(s, bb_length, bb_mult), keltner(s, kc_length, kc_mult)
    known = ~(np.isnan(bb["upper"]) | np.isnan(kc["upper"]))
    on = np.where(known, ((bb["upper"] < kc["upper"]) & (bb["lower"] > kc["lower"])).astype(np.float64), NAN)
    prev = np.concatenate(([NAN], on[:-1]))
    fired = np.where(known & (prev == prev), ((prev == 1.0) & (on == 0.0)).astype(np.float64), NAN)
    bars_on = np.full(len(s), NAN)
    c = 0.0
    for i in range(len(s)):
        if on[i] != on[i]:
            continue
        c = c + 1.0 if on[i] == 1.0 else 0.0
        bars_on[i] = c
    return {"on": on, "fired": fired, "bars_on": bars_on}


def vwap(s, anchor="00:00", bands=(1, 2), timezone="UTC"):
    lt = s.open_local(timezone)
    a = parse_hm(anchor)
    key = np.floor_divide(lt.day * 1440 + lt.minute - a, 1440)          # the anchored "day" each bar belongs to
    tp = (s.high + s.low + s.close) / 3
    w = s.volume if np.nansum(s.volume) > 0 else np.ones(len(s))
    out_v, out_sd = np.full(len(s), NAN), np.full(len(s), NAN)
    cw = cpv = cpv2 = 0.0
    last = None
    for i in range(len(s)):
        if key[i] != last:
            cw = cpv = cpv2 = 0.0
            last = key[i]
        cw += w[i]
        cpv += w[i] * tp[i]
        cpv2 += w[i] * tp[i] * tp[i]
        if cw > 0:
            v = cpv / cw
            out_v[i], out_sd[i] = v, np.sqrt(max(cpv2 / cw - v * v, 0.0))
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
    out = {k: np.full(len(s), NAN) for k in names}
    day, hi, lo, op, cl, done = None, NAN, NAN, NAN, NAN, 0.0
    for i in range(len(s)):
        if lt.day[i] != day:
            day, hi, lo, op, cl, done = lt.day[i], NAN, NAN, NAN, NAN, 0.0
        inside = lt.minute[i] >= a and close_min[i] <= b
        just = 0.0
        if inside:
            hi = s.high[i] if hi != hi else max(hi, s.high[i])
            lo = s.low[i] if lo != lo else min(lo, s.low[i])
            op = s.open[i] if op != op else op
            cl = s.close[i]
        if not done and hi == hi and close_min[i] >= b:
            done, just = 1.0, 1.0
        if hi != hi:
            out["complete"][i] = out["just_completed"][i] = 0.0
            continue
        o = out
        o["high"][i], o["low"][i], o["mid"][i], o["size"][i] = hi, lo, (hi + lo) / 2, hi - lo
        o["open"][i], o["close"][i], o["complete"][i], o["just_completed"][i] = op, cl, done, just
    return out


def prev_day(s, rollover="00:00", timezone="UTC"):
    """Yesterday's candle, with the day starting at `rollover` local time (17:00 New York = the FX day)."""
    lt = s.open_local(timezone)
    key = np.floor_divide(lt.day * 1440 + lt.minute - parse_hm(rollover), 1440)
    names = ("open", "high", "low", "close", "mid", "range")
    out = {k: np.full(len(s), NAN) for k in names}
    prev = None
    cur_key, o, h, lo, c = None, NAN, NAN, NAN, NAN
    for i in range(len(s)):
        if key[i] != cur_key:
            if cur_key is not None:
                prev = (o, h, lo, c)
            cur_key, o, h, lo, c = key[i], s.open[i], s.high[i], s.low[i], s.close[i]
        else:
            h, lo, c = max(h, s.high[i]), min(lo, s.low[i]), s.close[i]
        if prev:
            po, ph, pl, pc = prev
            out["open"][i], out["high"][i], out["low"][i], out["close"][i] = po, ph, pl, pc
            out["mid"][i], out["range"][i] = (ph + pl) / 2, ph - pl
    return out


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
    out = np.full(len(s), NAN)
    for i in range(len(s)):
        d = int(lt.day[i])
        if lt.minute[i] == t:
            if hist and hist[-1][0] == d:
                hist[-1] = (d, val[i])
            else:
                hist.append((d, val[i]))
        today = bool(hist) and hist[-1][0] == d
        if off == 0:
            out[i] = hist[-1][1] if today and lt.minute[i] >= t else NAN
        else:
            k = len(hist) - (1 if today else 0) + off  # `off` days before the last day ending before today
            out[i] = hist[k][1] if k >= 0 else NAN
    return {"value": out}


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


# name -> (function, outputs, time-based: reads `timezone`)
LIBRARY = {
    "sma": (sma, ["value"], False), "ema": (ema, ["value"], False), "wma": (wma, ["value"], False),
    "rsi": (rsi, ["value"], False), "atr": (atr, ["value"], False),
    "adx": (adx, ["adx", "plus_di", "minus_di"], False),
    "macd": (macd, ["line", "signal", "hist"], False), "stoch": (stoch, ["k", "d"], False),
    "bbands": (bbands, ["upper", "mid", "lower", "width"], False),
    "keltner": (keltner, ["upper", "mid", "lower"], False), "donchian": (donchian, ["upper", "lower", "mid"], False),
    "supertrend": (supertrend, ["line", "dir"], False), "squeeze": (squeeze, ["on", "fired", "bars_on"], False),
    "vwap": (vwap, ["value", "upper1", "lower1", "upper2", "lower2"], True),
    "session_range": (session_range, ["high", "low", "mid", "size", "open", "close", "complete", "just_completed"], True),
    "prev_day": (prev_day, ["open", "high", "low", "close", "mid", "range"], True),
    "price_at": (price_at, ["value"], True),
    "stdev": (stdev, ["value"], False), "zscore": (zscore, ["value"], False), "roc": (roc, ["value"], False),
    "highest": (highest, ["value"], False), "lowest": (lowest, ["value"], False),
}
RESERVED = {"model": "ML model indicators (fn: model) are reserved for a later version"}
# the longest look-back each indicator needs, in bars, for `requirements` and warm-up
WARMUP_KEYS = ("length", "slow", "k", "bb_length", "kc_length")
