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

7. Filing (part 2, not part of the rule: no new count): each candidate with >= FILE_MIN members and a shape that
   `words` can say (a tight range, a steady rise or fall, a rise then a drop, a fall then a rebound) becomes
   formations/discovered/<candidate id>.yaml (`status: untested`, source type `discovered`): detected by the
   `shape` indicator (strategy/indicators.py, the same paths) within the candidate's radius, its claim the scan's
   move in its direction over its horizon, with a chart in results/charts/<id>_shape.svg. The file's name is the
   candidate id, so the Formationer's test is that subject's trial: the ledger lets the count-ahead trial give way
   to it (evidence/ledger.py `pool`), one hypothesis, one count. A file already there (tested, or edited) is never
   rewritten; an archived one is never filed again.

The scans to run are listed in control/discover.yaml (a line `{symbol, tf}`, or `{symbols: [..], tfs: [..]}` for
every pair); the Lab's knowledge lane runs each due one as one task on a core (research/planners.py). Output:
data/formations/discover/<scan id>.json (every number), results/formations/discover/<scan id>.md and the filed
candidates.

8. The pace (part 4, `pace: verdicts`, the default): every scan's candidates raise m in the Formationer's BH, so a
   scan that would count new trials (one not run yet, or a failed one tried again) starts only when no filed
   candidate is still untested or testing, and only one at a time, in the file's order. Each scan's verdicts are
   in before the next one is counted, so a line can still be taken out of control/discover.yaml before it costs
   anything. `pace: none` runs every due scan. A scan run before its candidates were filed adds no count: never
   paced.
9. results/formations/discover/INDEX.md (written after each scan and each verdict on a discovered formation): every
   scan ever run (one taken out of control/discover.yaml too: its trials still count), what it counted in the
   ledger, what it filed and the verdicts read back from the formation files, and the scans' share of the pool
   `formations`.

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
FILE_MIN = 100                   # members a candidate needs to be filed as a formation (the 100-event floor)
RANGE_ATR = 1.5                  # a path within this high-low span is a tight range
STEADY = 0.25                    # a path that strays at most this share of its span beyond its start and end is steady
TURN_ATR = 0.5                   # a turn smaller than this (in ATR) is no turn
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
    """Row t = (close[t-n+1 .. t-1] - close[t]) / a[t], clipped; NaN where the path or the ATR isn't there yet. The
    engine's own (strategy.indicators.shape_paths_), so a filed candidate's `shape` detector reads the same numbers."""
    from ..strategy.indicators import shape_paths_
    return shape_paths_(close, a, n, CLIP)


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


def _control(root: Path) -> dict:
    try:
        doc = yaml.safe_load(control_file(root).read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        return {}
    return doc if isinstance(doc, dict) else {}


def scans(root: Path) -> list[Scan]:
    """Every scan in control/discover.yaml, in its order (`scans: [{symbol, tf, path?, horizon?, move_atr?}]`, or
    `{symbols: [..], tfs: [..], ...}` for each symbol on each timeframe); a bad line is skipped with a log line, a
    scan listed twice is one scan."""
    out, seen = [], set()
    for s in _control(root).get("scans") or []:
        try:
            pairs = ([(sym, tf) for sym in s["symbols"] for tf in s["tfs"]] if "symbols" in s
                     else [(s["symbol"], s["tf"])])
            extra = {k: type(getattr(Scan, k))(s[k]) for k in PARAMS if k in s}
            got = [Scan(str(sym), str(tf), **extra) for sym, tf in pairs]
        except (KeyError, TypeError, ValueError) as err:
            log.warning("control/discover.yaml: a scan skipped (%s): %s", err, s)
            continue
        for sc in got:
            if sc.id not in seen:
                seen.add(sc.id)
                out.append(sc)
    return out


def paced(root: Path) -> bool:
    """Step 8: `pace: verdicts` (the default) or `pace: none` in control/discover.yaml."""
    return str(_control(root).get("pace", "verdicts")).lower() != "none"


def waiting(root: Path) -> list[str]:
    """The filed candidates still untested or being tested (formations/discovered/): a new scan waits for them."""
    out = []
    for p in sorted(formation_dir(root).glob("*.yaml")):
        try:
            st = (yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("status")
        except (OSError, yaml.YAMLError):
            continue
        if st in ("untested", "testing"):
            out.append(p.stem)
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
    """The scans not run yet, one that failed on an earlier day (tried again once a day) and one run before its
    candidates were filed (step 7; the same clusters, nothing counted again); `have(symbol)` says
    whether the symbol's M1 history is on disk (default: data/bars/<broker>/<symbol>/M1 holds a month). Paced
    (step 8): of the scans that would count new trials, only the first, and none while a filed candidate waits."""
    today = today or date.today()
    if have is None:
        from ..research.topup import bars_dir
        bars = bars_dir(data)
        have = lambda sym: bars is not None and any((bars / sym / "M1").glob("*.csv.gz"))      # noqa: E731
    refile, new = [], []
    for s in scans(root):
        st = state(data, s)
        failed = st is not None and st.get("error")
        if not have(s.symbol):
            continue
        if st is None or (failed and str(st.get("at", ""))[:10] < f"{today}"):
            new.append(s)
        elif not failed and "filed" not in st:                   # a scan from before filing: once more (adds no count)
            refile.append(s)
    if new and paced(root):
        new = [] if waiting(root) else new[:1]
    return refile + new


# ---------------- running one scan ----------------
def count(data: Path, scan: Scan, cands: list[Candidate], now: datetime) -> int:
    """Each candidate not yet counted becomes one trial in the ledger's pool "formations"; returns how many."""
    led = Ledger(data)
    have = {r.get("fingerprint") for r in led.pool_all(POOL) if r.get("scan")}     # tested since: still counted
    n = 0
    for c in cands:
        if c.fingerprint in have:
            continue
        led.trial(POOL, c.id, None, discovery=False, at=now.isoformat(timespec="seconds"), ahead=True, scan=scan.id,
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
        rec["filed"] = file_candidates(root, rec)
        _write_json(out_json(data, scan), rec)
        p = out_md(root, scan)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(report(rec), encoding="utf-8", newline="\n")
        write_index(root, data, now)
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
            f"({rec['counted_now']} newly counted in the ledger, {len(rec.get('filed') or [])} filed as formations) "
            f"→ results/formations/discover/{rec['scan']}.md")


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
    filed = rec.get("filed") or []
    lines += ["", f"**Filed as formations** (≥ {FILE_MIN} members and a shape said in words; the Formationer tests "
              f"each, the inverse too): " + (", ".join(f"[{i}](../../../formations/discovered/{i}.yaml)" for i in filed)
                                             if filed else "none.")]
    return "\n".join(lines) + "\n"


# ---------------- every scan ever run, its count and its verdicts (step 9) ----------------
def index_path(root: Path) -> Path:
    return Path(root) / "results" / "formations" / "discover" / "INDEX.md"


def runs(data: Path) -> list[dict]:
    """Every scan's json on disk (data/formations/discover/), listed or not, oldest run first."""
    out = []
    for p in sorted((Path(data) / "formations" / "discover").glob("*.json")):
        try:
            out.append(json.loads(p.read_text(encoding="utf-8")))
        except (OSError, ValueError):
            continue
    return sorted(out, key=lambda r: str(r.get("at", "")))


def verdict(root: Path, cid: str) -> str:
    """A filed candidate's status, read from its formation file (formations/discovered/, or archive/ once failed)."""
    for p in (formation_dir(root) / f"{cid}.yaml", Path(root) / "formations" / "archive" / f"{cid}.yaml"):
        try:
            return str((yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("status") or "untested")
        except FileNotFoundError:
            continue
        except (OSError, yaml.YAMLError):
            return "unreadable"
    return "missing"


def index(root: Path, data: Path) -> dict:
    """The numbers of INDEX.md: every scan (control/discover.yaml's order, then the runs no longer listed), the
    ledger's discovery trials per scan, the filed candidates' verdicts, the pool's total."""
    root, data = Path(root), Path(data)
    led = Ledger(data)
    counted: dict[str, set] = {}
    for r in led.pool_all(POOL):
        if r.get("scan"):
            counted.setdefault(r["scan"], set()).add(r.get("fingerprint"))
    done = {r["scan"]: r for r in runs(data) if r.get("scan")}
    listed = scans(root)
    rows = [(s.id, s.symbol, s.tf, True, done.get(s.id)) for s in listed]
    ids = {s.id for s in listed}
    for sid in list(done) + sorted(set(counted) - set(done)):           # counted without a json: still counted
        if sid not in ids:
            r = done.get(sid)
            rows.append((sid, (r or {}).get("symbol", "?"), (r or {}).get("tf", "?"), False, r))
            ids.add(sid)
    out = []
    for sid, sym, tf, on, r in rows:
        filed = list((r or {}).get("filed") or [])
        verdicts: dict[str, int] = {}
        for cid in filed:
            v = verdict(root, cid)
            verdicts[v] = verdicts.get(v, 0) + 1
        out.append({"scan": sid, "symbol": sym, "tf": tf, "listed": on, "at": (r or {}).get("at"),
                    "error": (r or {}).get("error"), "events": (r or {}).get("events"),
                    "candidates": len((r or {}).get("candidates") or []) if r and not r.get("error") else None,
                    "counted": len(counted.get(sid, ())), "filed": filed, "verdicts": verdicts})
    nxt = next((x for x in out if x["listed"] and (x["at"] is None or x["error"])), None)
    return {"scans": out, "trials": sum(len(v) for v in counted.values()), "pool": len(led.pool(POOL)),
            "paced": paced(root), "waiting": waiting(root), "next": nxt["scan"] if nxt else None}


def write_index(root: Path, data: Path, now: datetime | None = None) -> Path:
    """results/formations/discover/INDEX.md (step 9)."""
    ix = index(root, data)
    now = now or datetime.now(UTC)
    share = f" ({ix['trials'] / ix['pool']:.0%} of it)" if ix["pool"] else ""
    if not ix["next"]:
        pace = "Every listed scan has run."
    elif not ix["paced"]:
        pace = f"Next: {ix['next']} (`pace: none`: every due scan runs)."
    elif ix["waiting"]:
        pace = (f"Next: {ix['next']}, waiting for the verdicts of {len(ix['waiting'])} filed candidate"
                f"{'s' if len(ix['waiting']) != 1 else ''} ({', '.join(ix['waiting'][:6])}"
                f"{' …' if len(ix['waiting']) > 6 else ''}).")
    else:
        pace = f"Next: {ix['next']} (no filed candidate waits for a verdict; it runs once its history is on disk)."
    lines = [f"# Formation discovery: every scan", "",
             f"Written {now:%Y-%m-%d %H:%M} UTC by the Lab (src/tradelab/formations/discover.py, steps 8-9). The scans "
             f"are listed in control/discover.yaml; one table per scan in this folder.", "",
             f"**Counted:** {ix['trials']} discovery candidates in the ledger's pool `formations`, which holds "
             f"{ix['pool']} trials{share}. Every trial raises m in the Formationer's Benjamini-Hochberg correction "
             f"(q = p · m / rank), so each scan makes every formation's test harder: a scan worth running finds "
             f"more than it costs.", "",
             f"**Pace:** {'one new scan at a time, after the last one’s verdicts' if ix['paced'] else 'none'}. {pace}",
             "", "| scan | symbol | tf | run | events | candidates | counted | filed | verdicts |",
             "|---|---|---|---|---|---|---|---|---|"]
    for x in ix["scans"]:
        run_at = ("error: " + str(x["error"])[:60]) if x["error"] else (str(x["at"])[:10] if x["at"] else "not yet")
        name = f"[{x['scan']}]({x['scan']}.md)" if x["at"] and not x["error"] else x["scan"]
        if not x["listed"]:
            name += " (no longer listed)"
        verd = ", ".join(f"{n} {v}" for v, n in sorted(x["verdicts"].items(), key=lambda kv: (-kv[1], kv[0]))) or "–"
        lines.append(f"| {name} | {x['symbol']} | {x['tf']} | {run_at} | {_n(x['events'])} | {_n(x['candidates'])} | "
                     f"{x['counted']} | {len(x['filed'])} | {verd} |")
    if not ix["scans"]:
        lines.append("| – | | | | | | | | no scan listed |")
    good = [cid for x in ix["scans"] for cid in x["filed"] if verdict(root, cid) == "confirmed"]
    lines += ["", "**Confirmed:** " + (", ".join(f"[{c}](../{c}.md)" for c in good) if good else "**Confirmed:** none yet.")]
    p = index_path(root)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return p


def _n(x) -> str:
    return "–" if x is None else f"{x:,}"


# ---------------- filing the candidates as formations (step 7) ----------------
def words(centroid) -> tuple[str, str] | None:
    """(the shape in plain words, its last leg: up | down | flat), or None when it has no plain shape (a zigzag)."""
    c = [float(v) for v in centroid]
    n, first = len(c), c[0]
    hi, lo = max(c), min(c)
    span = hi - lo
    if span < RANGE_ATR:
        return f"a tight range ({span:.1f} ATR high to low) over {n} bars", "flat"
    over, under = hi - max(first, 0.0), min(first, 0.0) - lo         # how far it strays beyond its start and end
    if max(over, under) <= STEADY * span:
        return (f"a steady {'rise' if first < 0 else 'fall'} of {abs(first):.1f} ATR over {n} bars",
                "up" if first < 0 else "down")
    if min(over, under) > STEADY * span:
        return None
    if over >= TURN_ATR and over > under:
        k = n - 1 - c.index(hi)
        return f"a rise of {hi - first:.1f} ATR, then a drop of {hi:.1f} ATR over the last {k} bars", "down"
    if under >= TURN_ATR:
        k = n - 1 - c.index(lo)
        return f"a fall of {first - lo:.1f} ATR, then a rebound of {-lo:.1f} ATR over the last {k} bars", "up"
    return None


def formation_dir(root: Path) -> Path:
    return Path(root) / "formations" / "discovered"


def chart_path(root: Path, cid: str) -> Path:
    return Path(root) / "results" / "charts" / f"{cid}_shape.svg"


def formation_doc(rec: dict, c: dict) -> dict | None:
    """A candidate (a record's `candidates` entry) as a formation file's content; None when it isn't filed."""
    said = words(c["centroid"])
    if c["members"] < FILE_MIN or said is None:
        return None
    text, leg = said
    up = c["direction"] == "up"
    kind = "breakout" if leg == "flat" else "continuation" if (leg == "up") == up else "reversal"
    p = rec["params"]
    move = f"a {p['move_atr']:g}-ATR move {c['direction']} within {p['horizon']} bars"
    lift = ""
    base = (rec.get("base_rate") or {}).get(c["direction"])
    if c.get("hit_rate") is not None and base:
        lift = f", {c['hit_rate']:.1%} of its {c['occurrences']} occurrences against {base:.1%} of all bars"
    return {
        "formation": "1", "id": c["id"],
        "name": f"{text[0].upper()}{text[1:]}, before {move} ({rec['symbol']} {rec['tf']})",
        "kind": kind,
        "source": {"type": "discovered", "ref": f"discovery scan {rec['scan']} (rule v{rec['v']}, seed {rec['seed']})",
                   "link": f"results/formations/discover/{rec['scan']}.md",
                   "chart": f"results/charts/{c['id']}_shape.svg",
                   "summary": (f"One of the k-means clusters of the {p['path']}-close paths (in ATR(14) against the last "
                               f"close) that came before {move}, {rec['period'][0]} to {rec['period'][1]}: "
                               f"{c['members']} members over {c['years']} years{lift} (in-sample counts, not a test). "
                               f"Counted in the ledger's pool formations when the scan found it.")},
        "description": (f"On {rec['tf']} bars: the last {p['path']} closes make {text} (within {c['radius']:g} ATR of "
                        f"the cluster's centre, the scan's own distance), and {move} is claimed to follow."),
        "market": {"symbols": [rec["symbol"]], "timeframes": [rec["tf"]]},
        "params": {"radius": c["radius"]},
        "indicators": {"atr": {"fn": "atr", "length": ATR_LEN},
                       "shape": {"fn": "shape", "centroid": [float(v) for v in c["centroid"]], "atr_length": ATR_LEN,
                                 "clip": CLIP}},
        "detect": {"long" if up else "short": "shape <= $radius"},
        "claim": {"horizon_bars": int(p["horizon"]), "direction": "with", "move_atr": float(p["move_atr"])},
        "status": "untested",
    }


def file_candidates(root: Path, rec: dict) -> list[str]:
    """Step 7: every candidate worth a look written as formations/discovered/<id>.yaml with its chart; the ids
    filed. A file already there is kept as it is (tested, or being tested); an archived one isn't filed again."""
    root = Path(root)
    out = []
    for c in rec["candidates"]:
        doc = formation_doc(rec, c)
        if doc is None:
            continue
        p = formation_dir(root) / f"{c['id']}.yaml"
        if (root / "formations" / "archive" / p.name).exists():
            continue
        if not p.exists():
            p.parent.mkdir(parents=True, exist_ok=True)
            head = (f"# Filed by the discovery scan {rec['scan']} (src/tradelab/formations/discover.py, "
                    f"{rec['at'][:10]}); already counted in the ledger. The Formationer writes status and results.\n")
            p.write_text(head + yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=110),
                         encoding="utf-8", newline="\n")
        cp = chart_path(root, c["id"])
        cp.parent.mkdir(parents=True, exist_ok=True)
        cp.write_text(chart(rec, c), encoding="utf-8", newline="\n")
        out.append(c["id"])
    return out


def chart(rec: dict, c: dict) -> str:
    """The candidate's shape (its centre, in ATR against the last close) and the claimed move after it, as SVG in
    the panel's style (analyzer/charts.py)."""
    from html import escape
    from ..analyzer.charts import ACCENT, GRID, MUTED, _svg
    pts, hz, mv = [float(v) for v in c["centroid"]], int(rec["params"]["horizon"]), float(rec["params"]["move_atr"])
    end = mv if c["direction"] == "up" else -mv
    w, h, l, r, t, b = 640, 260, 44, 24, 40, 28
    now, n = len(pts) - 1, len(pts) - 1 + hz
    hi, lo = max(max(pts), end, 0.0) + 0.3, min(min(pts), end, 0.0) - 0.3
    x = lambda i: l + (w - l - r) * i / n                               # noqa: E731
    y = lambda v: t + (h - t - b) * (hi - v) / (hi - lo)                # noqa: E731
    line = " ".join(f"{x(i):.1f},{y(v):.1f}" for i, v in enumerate(pts))
    body = [f"<line x1='{l}' x2='{w - r}' y1='{y(0):.1f}' y2='{y(0):.1f}' stroke='{GRID}' stroke-width='1'/>",
            f"<line x1='{x(now):.1f}' x2='{x(now):.1f}' y1='{t}' y2='{h - b}' stroke='{GRID}' stroke-width='1'/>",
            f"<text x='{l - 6}' y='{y(0) + 4:.1f}' font-size='10' fill='{MUTED}' text-anchor='end'>0</text>",
            f"<text x='{l - 6}' y='{y(hi) + 10:.1f}' font-size='10' fill='{MUTED}' text-anchor='end'>{hi:+.1f}</text>",
            f"<text x='{l - 6}' y='{y(lo):.1f}' font-size='10' fill='{MUTED}' text-anchor='end'>{lo:+.1f}</text>",
            f"<text x='{x(now) + 4:.1f}' y='{h - 8}' font-size='10' fill='{MUTED}'>now · ATR units</text>",
            f"<polyline points='{line}' fill='none' stroke='{ACCENT}' stroke-width='2' stroke-linejoin='round'>"
            f"<title>{escape(c['id'])}: {c['members']} members, radius {c['radius']:g} ATR</title></polyline>",
            f"<line x1='{x(now):.1f}' y1='{y(0):.1f}' x2='{x(n):.1f}' y2='{y(end):.1f}' stroke='{MUTED}' "
            f"stroke-width='2' stroke-dasharray='5 4'><title>the claim: {end:+g} ATR within {hz} bars</title></line>"]
    return _svg(w, h, f"{c['id']}: the shape and the claimed move", body)


def _pct(x) -> str:
    return "–" if x is None else f"{100 * x:.1f}%"
