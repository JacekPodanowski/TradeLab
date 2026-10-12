"""Formation discovery, part 1: the scan (PLAN.md direction 8, IDEAS.md I-021; docs/AI_TEAM.md → Formationer).

Shapes nobody published, found in our own history: on one symbol and timeframe, the price paths that come before a
large move are clustered, and every cluster is a candidate formation. The written rule (DISCOVER_V; a change of
any number below is a new scan, its candidates counted again):

1. The bars: the 10 years before the holdout (research.backfill.period_range("10Y")), from the M1 history on disk
   (formations/data.series: no bar reaching past the period's end, so the 6-month holdout is never seen).
2. The path at bar t: the closes of the PATH bars ending at t, each as (close - close[t]) / ATR(14)[t], clipped to
   +-CLIP: a shape in volatility units, known when bar t closes (nothing after t goes into it).
3. The large move after t: (close[t + HORIZON] - close[t]) / ATR[t] >= MOVE_ATR (up) or <= -MOVE_ATR (down). Only
   the bars after the path decide it (close[t] is the path's own last close, the trade's entry). Events are
   episodes, not bars: after an event at t, nothing before t + HORIZON + 1 is another event.
4. The clusters: the up paths and the down paths apart, k-means (k-means++ start, N_INIT starts, the lowest
   inertia kept) with the fixed SEED; k = clamp(events // PER_CLUSTER, K_MIN, K_MAX). The clusters are ordered by
   size (then their centroid), so the same bars give the same candidates with the same ids.
5. Every candidate is counted before any test: one trial in the evidence ledger's pool "formations" (p None,
   `discovery: false`, `scan`, `fingerprint`), which the Formationer's BH correction counts in its m (a test
   without a p-value counts). That pool also holds data/formations/tests.jsonl from before the ledger (the
   ledger imports it): the multiple-testing total never shrinks. A candidate already counted (same fingerprint)
   isn't counted again, so the same scan run twice adds nothing.
6. For each candidate, descriptive counts on the same bars (not a test, never a verdict): its members, the years
   they fall in, how often its shape occurs among all bars (nearest centroid and within the radius = the 75th
   percentile of the members' distances; episodes), how often the move follows, against the base rate.

The scans to run are listed in control/discover.yaml; the Lab's knowledge lane runs each due one as one task on a
core (research/planners.py). Output: data/formations/discover/<scan id>.json (every number) and
results/formations/discover/<scan id>.md. Parts 2-4 (candidates as formations/discovered/<id>.yaml, the
Formationer's test, the other symbols) come next; a candidate's file takes its id here as its name, so its later
test joins the trial already counted under that subject.

    tradelab research discover [--run] [--symbol NAS100 --tf H1]
"""
from __future__ import annotations

import hashlib
import json
import logging
from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from pathlib import Path

import numpy as np
import yaml

from ..evidence import Ledger

log = logging.getLogger("tradelab.formations.discover")
UTC = timezone.utc
DISCOVER_V = 1
POOL = "formations"              # the Formationer's FDR pool (formations/run.py)
SEED = 20261012
PATH = 12                        # bars in a path (its last bar is t)
HORIZON = 6                      # bars after t the move is measured over
MOVE_ATR = 2.0                   # a large move, in ATR(14) at t
ATR_LEN = 14
CLIP = 8.0                       # a path point further than this from close[t] (in ATR) is clipped
PER_CLUSTER = 250                # events a cluster should hold on average
K_MIN, K_MAX = 2, 12
N_INIT, ITERS = 8, 100
RADIUS_Q = 0.75                  # a bar's path is "this shape" within this quantile of the members' distances
MIN_EVENTS = 2 * K_MIN           # fewer events in a direction: no clusters for it
PARAMS = ("path", "horizon", "move_atr")


@dataclass(frozen=True)
class Scan:
    symbol: str
    tf: str
    path: int = PATH
    horizon: int = HORIZON
    move_atr: float = MOVE_ATR

    @property
    def phash(self) -> str:
        rule = {"v": DISCOVER_V, "seed": SEED, "path": self.path, "horizon": self.horizon, "move_atr": self.move_atr,
                "atr": ATR_LEN, "clip": CLIP, "per_cluster": PER_CLUSTER, "k": [K_MIN, K_MAX], "n_init": N_INIT,
                "radius_q": RADIUS_Q}
        return hashlib.sha1(json.dumps(rule, sort_keys=True).encode()).hexdigest()[:6]

    @property
    def id(self) -> str:
        return f"{self.symbol.lower()}_{self.tf.lower()}_{self.phash}"


@dataclass
class Candidate:
    id: str
    direction: str               # up | down: the move that follows
    members: int
    centroid: list[float]        # the path's closes vs close[t], in ATR, oldest first (the last is 0)
    radius: float
    years: int                   # distinct years its members fall in
    occurrences: int             # bars whose path is this shape (episodes)
    hits: int                    # of those, followed by the move in its direction
    fingerprint: str = ""
    extra: dict = field(default_factory=dict)

    @property
    def hit_rate(self) -> float | None:
        return self.hits / self.occurrences if self.occurrences else None


# ---------------- the scan's pieces (pure, on arrays) ----------------
def atr(high, low, close, n: int = ATR_LEN) -> np.ndarray:
    """Wilder's ATR, the engine's own (strategy.indicators.atr): bar t's value uses bars <= t only."""
    from ..strategy.indicators import atr as _atr
    from ..strategy.series import BarSeries
    t = np.arange(len(close), dtype=np.float64)
    return _atr(BarSeries.from_arrays("H1", t, close, high, low, close), n)["value"]


def paths(close: np.ndarray, a: np.ndarray, n: int = PATH) -> np.ndarray:
    """Row t = (close[t-n+1 .. t-1] - close[t]) / a[t], clipped; NaN where the path or the ATR isn't there yet."""
    close, a = np.asarray(close, dtype=np.float64), np.asarray(a, dtype=np.float64)
    out = np.full((len(close), n - 1), np.nan)
    if len(close) < n:
        return out
    win = np.lib.stride_tricks.sliding_window_view(close, n)            # row j = close[j .. j+n-1], ending at j+n-1
    end = np.arange(n - 1, len(close))
    with np.errstate(divide="ignore", invalid="ignore"):
        x = (win[:, :-1] - close[end, None]) / a[end, None]
    x[~(a[end] > 0)] = np.nan
    out[end] = np.clip(x, -CLIP, CLIP)
    return out


def moves(close: np.ndarray, a: np.ndarray, horizon: int = HORIZON) -> np.ndarray:
    """(close[t+horizon] - close[t]) / a[t]; NaN where the bars after t don't reach t+horizon."""
    close, a = np.asarray(close, dtype=np.float64), np.asarray(a, dtype=np.float64)
    out = np.full(len(close), np.nan)
    if len(close) > horizon:
        with np.errstate(divide="ignore", invalid="ignore"):
            out[:-horizon] = (close[horizon:] - close[:-horizon]) / a[:-horizon]
        out[~(a > 0)] = np.nan
    return out


def labels(close, a, horizon: int = HORIZON, move_atr: float = MOVE_ATR) -> np.ndarray:
    """+1 / -1 where a large move up / down follows bar t, 0 where none, NaN where the future isn't known."""
    m = moves(close, a, horizon)
    out = np.where(m >= move_atr, 1.0, np.where(m <= -move_atr, -1.0, 0.0))
    out[np.isnan(m)] = np.nan
    return out


def episodes(mask: np.ndarray, horizon: int) -> np.ndarray:
    """The bars where `mask` holds, oldest first, none within `horizon` bars after the one before (episodes)."""
    out, nxt = [], -1
    for t in np.flatnonzero(mask):
        if t >= nxt:
            out.append(t)
            nxt = t + horizon + 1
    return np.asarray(out, dtype=np.int64)


def kmeans(x: np.ndarray, k: int, seed: int = SEED, n_init: int = N_INIT, iters: int = ITERS) -> tuple[np.ndarray, np.ndarray]:
    """(centroids, assignment): k-means++ starts from one seeded generator, the run with the lowest inertia, then
    the clusters in a canonical order (size descending, then the centroid), so the result depends only on x."""
    rng = np.random.default_rng(seed)
    best = None
    for _ in range(n_init):
        c = _plusplus(x, k, rng)
        for _ in range(iters):
            d = ((x[:, None, :] - c[None, :, :]) ** 2).sum(axis=2)
            lab = d.argmin(axis=1)
            new = np.array([x[lab == j].mean(axis=0) if (lab == j).any() else c[j] for j in range(k)])
            if np.allclose(new, c, atol=1e-10, rtol=0):
                break
            c = new
        d = ((x[:, None, :] - c[None, :, :]) ** 2).sum(axis=2)
        lab = d.argmin(axis=1)
        inertia = float(d[np.arange(len(x)), lab].sum())
        if best is None or inertia < best[0] - 1e-9:
            best = (inertia, c, lab)
    _, c, lab = best
    sizes = np.bincount(lab, minlength=k)
    order = sorted(range(k), key=lambda j: (-sizes[j], tuple(np.round(c[j], 9))))
    remap = np.empty(k, dtype=np.int64)
    remap[order] = np.arange(k)
    return c[order], remap[lab]


def _plusplus(x: np.ndarray, k: int, rng) -> np.ndarray:
    c = [x[rng.integers(len(x))]]
    for _ in range(1, k):
        d = np.min(((x[:, None, :] - np.array(c)[None, :, :]) ** 2).sum(axis=2), axis=1)
        s = d.sum()
        c.append(x[rng.choice(len(x), p=d / s)] if s > 0 else x[rng.integers(len(x))])
    return np.array(c, dtype=np.float64)


def n_clusters(events: int) -> int:
    return int(min(K_MAX, max(K_MIN, events // PER_CLUSTER)))


def _fingerprint(scan: Scan, direction: str, centroid) -> str:
    key = {"scan": scan.id, "dir": direction, "c": [round(float(v), 3) for v in centroid]}
    return hashlib.sha1(json.dumps(key, sort_keys=True).encode()).hexdigest()[:12]


def scan_bars(scan: Scan, time, high, low, close) -> dict:
    """The scan on one series' arrays (oldest first): its events and candidates, every number (no file written)."""
    time, close = np.asarray(time, dtype=np.float64), np.asarray(close, dtype=np.float64)
    a = atr(high, low, close)
    x = paths(close, a, scan.path)
    lab = labels(close, a, scan.horizon, scan.move_atr)
    mv = moves(close, a, scan.horizon)
    ok = ~np.isnan(x).any(axis=1) & ~np.isnan(lab)
    years = np.array([datetime.fromtimestamp(t, UTC).year for t in time]) if len(time) else np.zeros(0, dtype=int)
    ev = episodes(ok & (lab != 0), scan.horizon)
    out = {"bars": int(len(close)), "valid": int(ok.sum()), "events": int(len(ev)), "candidates": [],
           "base_rate": {}, "directions": {}}
    for direction, sign in (("up", 1.0), ("down", -1.0)):
        idx = ev[lab[ev] == sign]
        out["base_rate"][direction] = round(float((lab[ok] == sign).mean()), 4) if ok.any() else None
        if len(idx) < MIN_EVENTS:
            out["directions"][direction] = {"events": int(len(idx)), "k": 0}
            continue
        k = n_clusters(len(idx))
        cen, asg = kmeans(x[idx], k)
        out["directions"][direction] = {"events": int(len(idx)), "k": k}
        valid = np.flatnonzero(ok)
        dall = ((x[valid][:, None, :] - cen[None, :, :]) ** 2).sum(axis=2) ** 0.5
        near = dall.argmin(axis=1)
        for j in range(k):
            mem = idx[asg == j]
            dist = (((x[mem] - cen[j]) ** 2).sum(axis=1)) ** 0.5
            radius = float(np.quantile(dist, RADIUS_Q))
            occ = episodes(np.isin(np.arange(len(close)), valid[(near == j) & (dall[:, j] <= radius)]), scan.horizon)
            hits = int((lab[occ] == sign).sum())
            centroid = [round(float(v), 4) for v in cen[j]] + [0.0]
            cid = f"disc_{scan.symbol.lower()}_{scan.tf.lower()}_{scan.phash}_{direction}{j + 1:02d}"
            c = Candidate(cid, direction, int(len(mem)), centroid, round(radius, 4),
                          int(len(set(years[mem].tolist()))), int(len(occ)), hits,
                          _fingerprint(scan, direction, cen[j]),
                          {"mean_move_atr": round(float(np.nanmean(mv[occ])), 4) if len(occ) else None,
                           "first": _day(time[mem].min()), "last": _day(time[mem].max())})
            out["candidates"].append(c)
    return out


def _day(t: float) -> str:
    return datetime.fromtimestamp(float(t), UTC).strftime("%Y-%m-%d")


# ---------------- the scans to run, their files ----------------
def control_file(root: Path) -> Path:
    return Path(root) / "control" / "discover.yaml"


def scans(root: Path) -> list[Scan]:
    """Every scan in control/discover.yaml (`scans: [{symbol, tf, path?, horizon?, move_atr?}]`); a bad line is
    skipped with a log line."""
    try:
        doc = yaml.safe_load(control_file(root).read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        return []
    out = []
    for s in doc.get("scans") or []:
        try:
            out.append(Scan(str(s["symbol"]), str(s["tf"]), **{k: type(getattr(Scan, k))(s[k]) for k in PARAMS if k in s}))
        except (KeyError, TypeError, ValueError) as err:
            log.warning("control/discover.yaml: a scan skipped (%s): %s", err, s)
    return out


def out_json(data: Path, scan: Scan) -> Path:
    return Path(data) / "formations" / "discover" / f"{scan.id}.json"


def out_md(root: Path, scan: Scan) -> Path:
    return Path(root) / "results" / "formations" / "discover" / f"{scan.id}.md"


def state(data: Path, scan: Scan) -> dict | None:
    try:
        return json.loads(out_json(data, scan).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def due(root: Path, data: Path, today: date | None = None, have=None) -> list[Scan]:
    """The scans not run yet, and one that failed on an earlier day (tried again once a day); `have(symbol)` says
    whether the symbol's M1 history is on disk (default: data/bars/<broker>/<symbol>/M1 holds a month)."""
    today = today or date.today()
    if have is None:
        from ..research.topup import bars_dir
        bars = bars_dir(data)
        have = lambda sym: bars is not None and any((bars / sym / "M1").glob("*.csv.gz"))      # noqa: E731
    out = []
    for s in scans(root):
        st = state(data, s)
        if (st is None or (st.get("error") and str(st.get("at", ""))[:10] < f"{today}")) and have(s.symbol):
            out.append(s)
    return out


# ---------------- running one scan ----------------
def count(data: Path, scan: Scan, cands: list[Candidate], now: datetime) -> int:
    """Each candidate not yet counted becomes one trial in the ledger's pool "formations"; returns how many."""
    led = Ledger(data)
    have = {r.get("fingerprint") for r in led.pool(POOL) if r.get("scan")}
    n = 0
    for c in cands:
        if c.fingerprint in have:
            continue
        led.trial(POOL, c.id, None, discovery=False, at=now.isoformat(timespec="seconds"), scan=scan.id,
                  fingerprint=c.fingerprint, n=c.members, date=f"{now:%Y-%m-%d}", origin="discover")
        n += 1
    return n


def run(root: Path, data: Path, scan: Scan, now: datetime | None = None, cache=None, bars=None) -> dict:
    """One scan: the bars, the clusters, every candidate counted in the ledger, then its json and report. `bars`
    (a BarSeries) replaces the history on disk (tests)."""
    from ..research import progress
    from ..research.backfill import period_range
    root, data = Path(root), Path(data)
    now = now or datetime.now(UTC)
    start, end = period_range("10Y", now)
    if bars is None:
        from . import data as fdata
        if cache is None:
            from ..backtest.run import default_cache
            cache = default_cache(root, data)
        bars = fdata.series(cache, scan.symbol, [scan.tf], start, end)[scan.tf]
    progress.part(1, 3)
    got = scan_bars(scan, bars.time, bars.high, bars.low, bars.close)
    progress.part(2, 3)
    with progress.shielded():                                    # counted, then written: never one without the other
        new = count(data, scan, got["candidates"], now)
        rec = {"scan": scan.id, "v": DISCOVER_V, "seed": SEED, "symbol": scan.symbol, "tf": scan.tf,
               "params": {k: getattr(scan, k) for k in PARAMS}, "at": now.isoformat(timespec="seconds"),
               "period": [f"{start:%Y-%m-%d}", f"{end:%Y-%m-%d}"], **{k: v for k, v in got.items() if k != "candidates"},
               "candidates": [_cand_dict(c) for c in got["candidates"]], "counted_now": new,
               "pool_trials": len(Ledger(data).pool(POOL))}
        _write_json(out_json(data, scan), rec)
        p = out_md(root, scan)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(report(rec), encoding="utf-8", newline="\n")
    return rec


def _cand_dict(c: Candidate) -> dict:
    return {"id": c.id, "direction": c.direction, "members": c.members, "years": c.years, "occurrences": c.occurrences,
            "hits": c.hits, "hit_rate": None if c.hit_rate is None else round(c.hit_rate, 4), "radius": c.radius,
            "centroid": c.centroid, "fingerprint": c.fingerprint, **c.extra}


def _write_json(p: Path, rec: dict) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(rec, indent=1), encoding="utf-8")
    tmp.replace(p)


def task(root: str, data: str, symbol: str, tf: str, params: dict, now: str) -> str:
    """A scan as a research scheduler task (research/planners.py, the knowledge lane): run() in a worker. A failure
    is written into the scan's json (tried again the next day), never lost."""
    scan = Scan(symbol, tf, **params)
    at = datetime.fromisoformat(now)
    try:
        rec = run(Path(root), Path(data), scan, at)
    except Exception as err:                                      # noqa: BLE001  the next day tries again
        log.exception("discovery scan %s failed", scan.id)
        _write_json(out_json(Path(data), scan), {"scan": scan.id, "at": at.isoformat(timespec="seconds"),
                                                 "error": f"{type(err).__name__}: {err}"[:300]})
        return f"discovery scan {scan.id}: error ({type(err).__name__})"
    return summary(rec)


def summary(rec: dict) -> str:
    return (f"discovery scan {rec['scan']}: {rec['events']} events, {len(rec['candidates'])} candidates "
            f"({rec['counted_now']} newly counted in the ledger) → results/formations/discover/{rec['scan']}.md")


def report(rec: dict) -> str:
    lines = [f"# Formation discovery: {rec['symbol']} {rec['tf']} (scan {rec['scan']})", "",
             f"Written {rec['at'][:16].replace('T', ' ')} UTC by the Lab (src/tradelab/formations/discover.py, rule "
             f"v{rec['v']}, seed {rec['seed']}). Bars {rec['period'][0]} → {rec['period'][1]} (before the holdout).", "",
             f"The path: {rec['params']['path']} closes in ATR(14) units against the last one; the large move: "
             f"{rec['params']['move_atr']} ATR over the next {rec['params']['horizon']} bars. {rec['bars']} bars, "
             f"{rec['valid']} with a path and a known future, {rec['events']} events (episodes). Base rate per bar: up "
             f"{_pct(rec['base_rate'].get('up'))}, down {_pct(rec['base_rate'].get('down'))}.", "",
             "**Not a test.** Every candidate is one trial in the evidence ledger's pool `formations` (p = 1 until the "
             "Formationer tests it), so the BH correction counts it. The occurrence and hit counts are on the same "
             "bars the clusters came from: they describe a shape, they prove nothing.", "",
             f"Counted in the ledger by this run: {rec['counted_now']} (a candidate counted before isn't counted "
             f"again); the pool `formations` now holds {rec['pool_trials']} trials.", "",
             "| candidate | move | members | years | occurrences | hit rate | vs base | mean move (ATR) | shape (oldest → last) |",
             "|---|---|---|---|---|---|---|---|---|"]
    for c in rec["candidates"]:
        base = rec["base_rate"].get(c["direction"]) or 0
        lift = f"×{c['hit_rate'] / base:.2f}" if c["hit_rate"] is not None and base else "–"
        shape = " ".join(f"{v:+.1f}" for v in c["centroid"])
        mm = "–" if c.get("mean_move_atr") is None else f"{c['mean_move_atr']:+.2f}"
        lines.append(f"| {c['id']} | {c['direction']} | {c['members']} | {c['years']} | {c['occurrences']} | "
                     f"{_pct(c['hit_rate'])} | {lift} | {mm} | {shape} |")
    if not rec["candidates"]:
        lines.append("| – | | | | | | | | too few events for a cluster |")
    return "\n".join(lines) + "\n"


def _pct(x) -> str:
    return "–" if x is None else f"{100 * x:.1f}%"
