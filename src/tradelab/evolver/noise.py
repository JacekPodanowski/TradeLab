"""Shuffled price paths for the climb's noise test (T-82, tools audit A-27 part 3; docs/EVOLUTION.md §4).

A null chain climbs on a path made of the symbol's own M1 bars in another order: the same volatility, the same
hours of the day, no edge. The real chain's gain must beat what the climb finds on such paths (climb.py, the
gate decide.climb_noise). A path is built like this, over the history from the first cached month up to `until`
(the train window's end, so the check years never enter it):

    pieces   every UTC hour of M1 bars is a piece: its bars as moves from the bar before (open, high, low, close
             as log offsets from the previous close), its slot (the hour in the symbol's trading-day time zone,
             and whether it opens after a break of over 6 hours: a weekend or a holiday) and its trading day
    blocks   the trading days in blocks of `block_days` (20, about a month): the blocks are permuted, so a calm
             month and a wild one move together (the volatility clusters stay) but their order is random (no trend
             and no momentum from one month to the next survives)
    hours    target block i takes its pieces from source block perm[i]: each hour of each target day gets the same
             hour of a random day of the source block (without replacement while it lasts), so a day's hours come
             from different days (no move inside a day carries on to its next hour) while each hour keeps its own
             volatility and its spread profile still fits the clock
    drift    each piece's move gets its slot's mean move taken out and the whole history's mean move put back,
             spread evenly over its bars: a time-of-day drift never survives, the market's long drift does (a
             long-only version earns it on noise as on the real prices)

Prices are the path's own (the real level at the start, then the shuffled moves). The bar times are the target
hour's with the source bars' minutes, so coverage, weekends and every timeframe (built from M1 by the bar cache)
behave as on the real bars. A path is fixed by (symbol, seed, block_days, until) and the bars on disk: every
worker process builds the same one. It is built for whichever symbol a backtest asks for, so a null chain that
widens (a symbol group added, T-121) runs its added symbols on their own shuffled paths too.

    noise_cache(cache, symbol, {"seed": 7, "block_days": 20, "until": "2023-04-01T00:00:00+00:00"}) -> a BarCache
    that serves the path (backtest.run.backtest(..., noise=...) uses it)
"""
from __future__ import annotations

import zlib
from datetime import datetime, timezone
from functools import lru_cache

import numpy as np

from ..market.bar_cache import BarCache, _offset, bucket

UTC = timezone.utc
PIECE_S = 3600                                   # a piece = one UTC hour of M1 bars
BREAK_S = 6 * 3600                               # a piece after a longer gap opens after a break (weekend, holiday)
BLOCK_DAYS = 20
MONTHS_KEPT = 36                                 # synthetic months kept per path and process

_PIECES: dict = {}
_CACHES: dict = {}


def _months(cache: BarCache, symbol: str) -> list[int]:
    out = []
    for p in cache.dir(symbol).glob("*.csv.gz"):
        try:
            y, m = p.name[:7].split("-")
            out.append(int(y) * 12 + int(m) - 1)
        except ValueError:
            continue
    return sorted(out)


class Pieces:
    """The real history of one symbol up to `until`, cut into hour pieces (numpy arrays, one entry a piece)."""

    def __init__(self, cache: BarCache, symbol: str, until: float):
        from ..symbols import trading_day
        close, tz = day = trading_day(symbol)
        hour, ym, i0, i1, pc, net, gap, first_t = [], [], [], [], [], [], [], []
        prev_c, prev_t = None, None
        for k in _months(cache, symbol):
            arr = cache._arrays(symbol, k // 12, k % 12 + 1)
            if not len(arr) or arr[0, 0] >= until:
                continue
            arr = arr[:np.searchsorted(arr[:, 0], until, "left")]
            if not len(arr):
                continue
            t = arr[:, 0].astype(np.int64)
            h = t - t % PIECE_S
            starts = np.flatnonzero(np.r_[True, h[1:] != h[:-1]])
            ends = np.r_[starts[1:], len(t)]
            closes = np.log(np.maximum(arr[:, 4], 1e-12))
            before = np.r_[closes[0] if prev_c is None else prev_c, closes[:-1]]   # each bar's previous close
            before_t = np.r_[t[0] if prev_t is None else prev_t, t[:-1]]
            if prev_c is None:
                before[0] = np.log(max(arr[0, 1], 1e-12))                           # the first bar: from its open
            hour.append(h[starts])
            ym.append(np.full(len(starts), k))
            i0.append(starts)
            i1.append(ends)
            pc.append(before[starts])
            net.append(closes[ends - 1] - before[starts])
            gap.append(t[starts] - before_t[starts])
            first_t.append(t[starts])
            prev_c, prev_t = closes[-1], int(t[-1])
        cat = (lambda xs, dt: np.concatenate(xs).astype(dt) if xs else np.empty(0, dt))
        self.hour, self.ym = cat(hour, np.int64), cat(ym, np.int64)
        self.i0, self.i1 = cat(i0, np.int64), cat(i1, np.int64)
        self.pc, self.net = cat(pc, np.float64), cat(net, np.float64)
        gap, first_t = cat(gap, np.int64), cat(first_t, np.int64)
        uh, inv = np.unique(self.hour // 3600, return_inverse=True)
        off = np.array([_offset(tz, int(x)) for x in uh], dtype=np.int64)[inv] if len(uh) else np.empty(0, np.int64)
        local = ((self.hour + off) // 3600) % 24
        self.slot = local + 24 * (gap > BREAK_S)
        days = np.array([bucket(int(x), "D1", day) for x in first_t], dtype=np.int64)
        self.day = np.unique(days, return_inverse=True)[1].astype(np.int64)

    def __len__(self) -> int:
        return len(self.hour)


def pieces(cache: BarCache, symbol: str, until: float) -> Pieces:
    key = (str(cache.root), symbol, until)
    if key not in _PIECES:
        if len(_PIECES) >= 3:                    # a few symbols' histories per process (~60k pieces each)
            _PIECES.pop(next(iter(_PIECES)))
        _PIECES[key] = Pieces(cache, symbol, until)
    return _PIECES[key]


def shuffle(P: Pieces, symbol: str, seed: int, block_days: int = BLOCK_DAYS) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(src, delta, level): for each target piece the source piece it takes, the drift added to its move, and the
    path's log price before it."""
    n = len(P)
    if not n:
        return np.empty(0, np.int64), np.empty(0), np.empty(0)
    rng = np.random.default_rng([int(seed), zlib.crc32(symbol.encode())])
    block = P.day // max(1, int(block_days))
    nb = int(block.max()) + 1
    perm = rng.permutation(nb)
    by_block_slot: dict[tuple[int, int], np.ndarray] = {}
    order = np.lexsort((np.arange(n), P.slot, block))
    keys = block[order] * 64 + P.slot[order]
    cuts = np.flatnonzero(np.r_[True, keys[1:] != keys[:-1], True])
    for a, b in zip(cuts[:-1], cuts[1:]):
        i = order[a]
        by_block_slot[(int(block[i]), int(P.slot[i]))] = order[a:b]
    by_slot = {int(s): np.flatnonzero(P.slot == s) for s in np.unique(P.slot)}
    src = np.arange(n)
    for (bt, sl), targets in by_block_slot.items():
        pool = by_block_slot.get((int(perm[bt]), sl))
        if pool is None:
            pool = by_slot[sl]                    # the source block has no such hour: any day's
        take = rng.permutation(pool)
        if len(take) < len(targets):
            take = np.r_[take, rng.choice(pool, len(targets) - len(take))]
        src[targets] = take[:len(targets)]
    mean_all = float(P.net.mean())
    slot_mean = {s: float(P.net[ix].mean()) for s, ix in by_slot.items()}
    delta = mean_all - np.array([slot_mean[int(s)] for s in P.slot[src]])
    moves = P.net[src] + delta
    level = P.pc[0] + np.r_[0.0, np.cumsum(moves)[:-1]]
    return src, delta, level


class NoiseCache(BarCache):
    """A bar cache serving one shuffled path of one symbol (other symbols: the real bars). Everything that reads
    M1 goes through `_arrays`, so the timeframes, the trading day and the coverage behave as on the real cache."""

    def __init__(self, base: BarCache, symbol: str, seed: int, block_days: int, until: float):
        super().__init__(base.root, base.source)
        self.base, self.symbol, self.seed, self.block_days, self.until = base, symbol, int(seed), int(block_days), until
        self._real = base._arrays
        self._arrays = lru_cache(maxsize=MONTHS_KEPT)(self._noise_month)
        self._path = None

    def ensure(self, symbol, tf, start, end):
        return self.base.ensure(symbol, tf, start, end)

    def _shuffled(self):
        if self._path is None:
            P = pieces(self.base, self.symbol, self.until)
            self._path = (P, *shuffle(P, self.symbol, self.seed, self.block_days))
        return self._path

    def _noise_month(self, symbol, year, month) -> np.ndarray:
        if symbol != self.symbol:
            return self._real(symbol, year, month)
        P, src, delta, level = self._shuffled()
        k = year * 12 + month - 1
        mine = np.flatnonzero(P.ym == k)
        if not len(mine):                         # before the history or from `until` on: never read by a null run
            return self._real(symbol, year, month)
        parts = []
        for j in mine:
            s = src[j]
            rows = self._real(symbol, int(P.ym[s]) // 12, int(P.ym[s]) % 12 + 1)[P.i0[s]:P.i1[s]]
            m = len(rows)
            ramp = (delta[j] * np.arange(1, m + 1) / m)[:, None]
            out = np.empty((m, 6), dtype=np.float64)
            out[:, 0] = P.hour[j] + (rows[:, 0] - P.hour[s])
            out[:, 1:5] = np.exp(level[j] + (np.log(np.maximum(rows[:, 1:5], 1e-12)) - P.pc[s]) + ramp)
            out[:, 5] = rows[:, 5]
            parts.append(out)
        a = np.concatenate(parts)
        a.setflags(write=False)
        return a


def noise_cache(cache: BarCache, symbol: str, noise: dict) -> NoiseCache:
    """The path of `noise` = {seed, block_days, until} for `symbol` over this real cache (kept per process)."""
    until = noise.get("until")
    z = datetime.fromisoformat(until).timestamp() if isinstance(until, str) else float(until)
    key = (id(cache), symbol, int(noise["seed"]), int(noise.get("block_days") or BLOCK_DAYS), z)
    if key not in _CACHES:
        if len(_CACHES) >= 8:
            _CACHES.clear()
        _CACHES[key] = NoiseCache(cache, symbol, int(noise["seed"]), int(noise.get("block_days") or BLOCK_DAYS), z)
    return _CACHES[key]


__all__ = ["NoiseCache", "Pieces", "noise_cache", "pieces", "shuffle", "BLOCK_DAYS"]
