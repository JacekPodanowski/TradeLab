"""Luck: the multiple-testing gates over our own R streams (PLAN.md → For the Developer, 2026-10-15;
research/methods/method-many-rules-false-discovery-control.md) → results/data/luck.csv, read by results/COMPARE.md.

A handful of versions passed out of hundreds tried: which of them would the best of that many unskilled tries reach
by luck alone? Two answers, over each compared version (research/compare.py `versions`: the trading versions and the
candidates) and each judged period (5Y, 10Y), on the backfill cells' trades (data/research/backfill/, the current cost
model; the periods end where the 6-month holdout begins):

    dsr   the Deflated Sharpe Ratio (Bailey & López de Prado 2014, evidence/stats.py `deflated_sharpe`) of the
          version's per-trade R: P(its true Sharpe per trade beats what the best of N unskilled tries reaches). Each
          try's Sharpe is judged against its own noise (the null's 1 / (trades - 1)): tries of 100 and of 5,000
          trades, and the many cost-dragged losers, would blow up the paper's cross-try variance. There is no single
          right N for correlated tries (method item 5), so the band's two ends are reported:
              families   N = every family ever backfilled in the period (one idea each: versions of one family
                         are near copies; the low end)
              every try  N = every version ever backfilled in the period, archive included, + every evolver trial
                         in the evidence ledger + every research-job variant (research/jobs.py; the high end)
    rc    White's Reality Check (White 2000), studentised and recentred as Hansen's SPA (2005: a clearly losing
          try keeps its loss, so the many losers don't raise the bar), with Romano & Wolf's stepdown (2005) for a
          p-value per version (Hsu, Hsu & Kuan 2010): every backfilled version's daily R over the period (zero on a day
          without a closed trade), one stationary bootstrap (Politis & Romano 1994, mean block √days) shared by all,
          each draw recentred so no version has skill; t = √days · mean / sd. `library p` = the version's adjusted
          p among every version (the search's correlation is in the bootstrap: no trial count to get wrong);
          `family p` = the same among its own family's versions (the search that picked it in its family).
          A research job's sweep variants (and a filter's `+`) on the period are columns of both bootstraps too
          (research/jobs.py keeps their daily R, data/research/jobs/daily/; clipped to the backfill's days): the
          best of a sweep's values can't hide behind the one version that was kept. `sweeps` = how many.

The verdict per version × period (≥ archive.rule's min_trades trades, else `under N trades`): `beats luck` when the
DSR clears commit.holdout's dsr min (control/evidence.yaml) at both ends of the band and the library p is ≤ P_MAX;
`luck can explain it` when it clears neither; else `mixed`. Information only: nothing is chosen, archived or switched
here, so it adds no trial to the evidence ledger. The DSR's N counts every job variant ever tried; the bootstrap
holds the ones that kept their daily R (sweeps answered since 2026-10-16; older ones are counted in N only).

    trades(cells) -> ([R per trade], {day: R})       one version's period
    sweeps(data, period, lib) -> {name: (family, days, daily R)}   the research jobs' variants in the bootstrap
    stationary_index(rng, t, block) -> idx            one stationary-bootstrap draw of positions
    stationary_runs(rng, t, block) -> (starts, lens)  the same draw as its runs (what stepdown sums)
    stepdown(x, draws, block, seed) -> (t, p)         studentised Reality Check, Romano-Wolf adjusted p per column
    analyse(root, data, period) -> [row, ...]         every compared version's row in one period
    write(root, data, now, force) -> bool             results/data/luck.csv, once a day
    load(root) -> {(version, period): row}            what results/COMPARE.md reads
"""
from __future__ import annotations

import csv
import io
import math
import re
from datetime import datetime, timezone
from pathlib import Path

UTC = timezone.utc
PERIODS = ("5Y", "10Y")
P_MAX = 0.05                     # the library p a version must reach
DRAWS = 1000                     # bootstrap draws
CSV = Path("results") / "data" / "luck.csv"
LUCK_V = 3                       # bump when the method changes: the file is redone the same day
COLS = ("version", "period", "n", "sr", "n_families", "dsr_families", "n_tries", "dsr_tries", "library_p",
        "library_k", "sweeps", "family_p", "family_k", "verdict", "at")


# ---------------- the data ----------------
def trades(cells: list[dict]):
    """A version's period over its cells: (R of every trade, its days, their daily R summed over its tracks), numpy
    arrays (hundreds of versions are held at once); None when a cell has no trade log (an old summary)."""
    import numpy as np
    from ..evolver.score import cell_series, combine, dedup_cells
    rs, series = [], []
    for c in dedup_cells(cells)[0]:                     # the same trade on two tracks counts once
        log, sr = c.get("trade_log"), cell_series(c)
        if log is None or sr is None:
            return None
        ir = (c.get("trade_fields") or ["open", "exit", "side", "r"]).index("r")
        rs += [float(t[ir]) for t in log]
        series.append(sr)
    s = combine(series)
    return np.array(rs, dtype=float), np.fromiter(s.keys(), dtype=np.int64), np.fromiter(s.values(), dtype=float)


def library(data: Path, period: str) -> dict[str, tuple]:
    """{"family@vN": trades(...)} of every version with a done period in data/research/backfill/ (the archive
    included: its tests still count)."""
    from .candidates import period_cells
    out = {}
    base = Path(data) / "research" / "backfill"
    for fd in sorted(base.iterdir()) if base.is_dir() else []:
        for vd in sorted(fd.iterdir()) if fd.is_dir() else []:
            m = re.fullmatch(r"v(\d+)", vd.name)
            if not m:
                continue
            cells = period_cells(data, fd.name, int(m[1]), period)
            got = trades(cells) if cells else None
            if got is not None:
                out[f"{fd.name}@v{m[1]}"] = got
    return out


def sweeps(data: Path, period: str, lib: dict[str, tuple]) -> dict[str, tuple]:
    """{"<job>-<hash>:family@vN|variant": (family, days, daily R)} of the research jobs' variants kept for `period`
    (research/jobs.py `variant_series`), clipped to the library's days (a job's period ends where it ran, a backfill
    cell's where it ran: a few days apart); none without a library to stand beside."""
    import numpy as np
    from .jobs import variant_series
    if not lib:
        return {}
    days = [v[1] for v in lib.values() if len(v[1])]
    if not days:
        return {}
    lo, hi = min(int(d.min()) for d in days), max(int(d.max()) for d in days)
    out = {}
    for name, (fam, d, r) in variant_series(data, period).items():
        d, r = np.asarray(d, dtype=np.int64), np.asarray(r, dtype=float)
        keep = (d >= lo) & (d <= hi)
        if keep.any():
            out[name] = (fam, d[keep], r[keep])
    return out


def ledger_tries(data: Path) -> int:
    """Every evolver trial in the evidence ledger and every research-job variant."""
    from ..evidence.ledger import Ledger
    from .jobs import variants_tried
    n = sum(1 for r in Ledger(data).rows("trial") if str(r.get("pool") or "").startswith("evolver:"))
    return n + variants_tried(data)


# ---------------- the statistics ----------------
def stationary_index(rng, t: int, block: float):
    """Positions 0..t-1 of one stationary-bootstrap draw: runs of consecutive days (circular) of geometric length,
    mean `block`, each from a random start."""
    import numpy as np
    new = rng.random(t) < 1.0 / max(block, 1.0)
    new[0] = True
    seg = np.cumsum(new) - 1
    first = np.flatnonzero(new)
    starts = rng.integers(0, t, size=len(first))
    return (starts[seg] + np.arange(t) - first[seg]) % t


def stationary_runs(rng, t: int, block: float):
    """The same draw as stationary_index as its runs: (start position of each run, its length)."""
    import numpy as np
    new = rng.random(t) < 1.0 / max(block, 1.0)
    new[0] = True
    first = np.flatnonzero(new)
    starts = rng.integers(0, t, size=len(first))
    return starts, np.diff(np.append(first, t))


def stepdown(x, draws: int = DRAWS, block: float | None = None, seed: int = 0):
    """x: (days × k) daily R. One-sided H0 for each column: mean ≤ 0. Returns (t, p): each column's studentised
    statistic √days · mean / sd and its stepdown p (the Reality Check's p for the best column; a column with no
    swing: t 0, p 1). Each draw is recentred (its mean minus the sample mean) so it holds the null, studentised by
    each column's own sd so a noisy column can't swamp the max, and a clearly losing column (t ≤ -√(2 log log
    days)) keeps its own negative mean, so a library full of cost-dragged losers doesn't raise the bar (Hansen's
    consistent SPA, 2005); with Romano & Wolf's stepdown this is Hsu, Hsu & Kuan's stepwise SPA (2010)."""
    import numpy as np
    x = np.asarray(x, dtype=float)
    t_days, k = x.shape
    if t_days < 2:
        return np.zeros(k), np.ones(k)
    mean, sd = x.mean(axis=0), x.std(axis=0, ddof=1)
    live = sd > 0
    scale = np.where(live, math.sqrt(t_days) / np.where(live, sd, 1.0), 0.0)
    stat = mean * scale
    keep = np.where(stat <= -math.sqrt(2 * math.log(max(math.log(t_days), 1.0 + 1e-9))), mean, 0.0)
    rng = np.random.default_rng(seed)
    block = block or math.sqrt(t_days)
    order = np.argsort(-stat, kind="stable")                    # best first
    cum = np.zeros((t_days + 1, k))                             # a draw's mean from its runs' sums: √days runs, not
    np.cumsum(x, axis=0, out=cum[1:])                           # days rows, per draw (thousands of sweep columns)
    del x
    hits = np.zeros(k)
    for _ in range(draws):
        s0, ln = stationary_runs(rng, t_days, block)
        end = s0 + ln                                           # a run past the last day wraps to the first
        tot = (cum[np.minimum(end, t_days)] - cum[s0] + cum[np.where(end > t_days, end - t_days, 0)]).sum(axis=0)
        bs = (tot / t_days - mean + keep) * scale
        tail = np.maximum.accumulate(bs[order][::-1])[::-1]     # max over the columns not yet rejected
        hits += tail >= stat[order] - 1e-12
    p_sorted = np.maximum.accumulate((1 + hits) / (draws + 1))  # stepdown: never below a better column's p
    p = np.empty(k)
    p[order] = p_sorted
    p[~live] = 1.0
    return stat, p


def _matrix(series: list[tuple]):
    """The (days × k) matrix of several (days, daily R) over the union of their days, zero where one has no day."""
    import numpy as np
    days = np.unique(np.concatenate([d for d, _ in series]))
    x = np.zeros((len(days), len(series)))
    for j, (d, v) in enumerate(series):
        x[np.searchsorted(days, d), j] = v
    return x


def dsr_min(root: Path) -> float:
    """commit.holdout's DSR bar (control/evidence.yaml), 0.95 when it can't be read."""
    try:
        from ..evidence.config import load
        return float(dict(load(root).resolved_steps("commit.holdout"))["dsr"]["min"])
    except Exception:                                            # noqa: BLE001  the paper's own bar
        return 0.95


def verdict(row: dict, need: float, min_trades: int) -> str:
    if row["n"] < min_trades:
        return f"under {min_trades} trades"
    d = [row[k] is not None and row[k] >= need for k in ("dsr_families", "dsr_tries")]
    rc = row["library_p"] is not None and row["library_p"] <= P_MAX
    if all(d) and rc:
        return "beats luck"
    if not any(d) and not rc:
        return "luck can explain it"
    return "mixed"


# ---------------- one period ----------------
def analyse(root: Path, data: Path, period: str, names: list[str], draws: int = DRAWS) -> list[dict]:
    """Every name's row in `period` (names without a done period are left out)."""
    from ..archive import rule
    from ..evidence.stats import deflated_sharpe
    lib = library(data, period)
    todo = [n for n in names if n in lib]
    if not todo:
        return []
    fams = sorted({n.split("@v")[0] for n in lib})
    n_fam, n_try = len(fams), len(lib) + ledger_tries(data)
    keys = [n for n in sorted(lib) if len(lib[n][0]) > 0]
    sw = sweeps(data, period, lib)
    cols = {n: lib[n][1:] for n in keys} | {n: v[1:] for n, v in sw.items()}
    fam_of = {n: n.split("@v")[0] for n in keys} | {n: v[0] for n, v in sw.items()}
    names_ = list(cols)
    _, p_lib = stepdown(_matrix([cols[n] for n in names_]), draws) if names_ else ([], [])
    col = {n: i for i, n in enumerate(names_)}
    fam_p: dict[str, float] = {}
    fam_k: dict[str, int] = {}
    for f in {n.split("@v")[0] for n in todo}:
        mine = [n for n in names_ if fam_of[n] == f]
        fam_k[f] = len(mine)
        if mine:
            _, pf = stepdown(_matrix([cols[n] for n in mine]), draws)
            fam_p.update((n, float(x)) for n, x in zip(mine, pf) if n in lib)
    need, mt = dsr_min(root), rule(root)["proof_trades"]
    out = []
    for n in todo:
        rs = lib[n][0].tolist()
        a, b = deflated_sharpe(rs, n_fam, None), deflated_sharpe(rs, n_try, None)
        f = n.split("@v")[0]
        row = {"version": n, "period": period, "n": len(rs), "sr": a["sr"], "n_families": n_fam,
               "dsr_families": a["dsr"], "n_tries": n_try, "dsr_tries": b["dsr"],
               "library_p": float(p_lib[col[n]]) if n in col else None, "library_k": len(names_),
               "sweeps": len(sw), "family_p": fam_p.get(n), "family_k": fam_k.get(f, 0)}
        row["verdict"] = verdict(row, need, mt)
        out.append(row)
    return out


# ---------------- the file ----------------
def _cell(v) -> str:
    if v is None:
        return ""
    return f"{v:.4f}" if isinstance(v, float) else str(v)


def csv_text(rows: list[dict], now: datetime) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=COLS, lineterminator="\n")
    w.writeheader()
    for r in rows or [{}]:                                       # nothing measured yet: one empty row keeps the day
        w.writerow({k: _cell(r.get(k)) for k in COLS} | {"at": f"{now:%Y-%m-%d} luck v{LUCK_V}"})
    return buf.getvalue()


def write(root: Path, data: Path, now: datetime | None = None, force: bool = False, draws: int = DRAWS) -> bool:
    """results/data/luck.csv, once a day (unless `force`): every row carries the day it was measured."""
    from .compare import versions
    root, now = Path(root), now or datetime.now(UTC)
    pc = root / CSV
    try:
        old = pc.read_text(encoding="utf-8")
    except OSError:
        old = ""
    if not force and f",{now:%Y-%m-%d} luck v{LUCK_V}\n" in old:
        return False
    names = sorted(versions(root))
    rows = [r for p in PERIODS for r in analyse(root, data, p, names, draws)]
    text = csv_text(rows, now)
    if text == old:
        return False
    pc.parent.mkdir(parents=True, exist_ok=True)
    pc.write_text(text, encoding="utf-8", newline="\n")
    return True


def load(root: Path) -> dict[tuple[str, str], dict]:
    """{(version, period): row} from results/data/luck.csv (empty before the Lab wrote it)."""
    try:
        with (Path(root) / CSV).open(encoding="utf-8", newline="") as f:
            return {(r["version"], r["period"]): r for r in csv.DictReader(f) if r.get("version")}
    except (OSError, KeyError):
        return {}


def summary(rows: dict[tuple[str, str], dict], version: str) -> str:
    """One COMPARE.md cell: the verdict per period."""
    cells = [f"{p} {rows[(version, p)]['verdict']}" for p in PERIODS if (version, p) in rows]
    return " · ".join(cells) if cells else "not measured yet"
