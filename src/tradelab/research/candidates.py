"""Candidates (owner, 2026-10-06): a strategy version profitable in every backfill period is a candidate for a good
strategy, so it gets its two tests at once, without waiting for an agent:

    auto-placebo-<family>-v<N>.yaml   job: placebo, 5Y and 10Y: does its direction beat a coin at the same moments?
    auto-stress-<family>-v<N>.yaml    job: backtest, 5Y and 10Y, at STRESS_X times the model's slippage on every
                                      symbol it trades (tools audit A-25: real fills were worse than modelled)
    auto-regime-<family>-v<N>.yaml    job: filter, 5Y and 10Y (10Y alone when that is too many runs): its trades
                                      split by the regime at entry (REGIME_FILTERS: calm or expanding volatility, the
                                      daily trend, the side of the 12-month return); per family its pinned or newest candidate (Inventor, 2026-10-15: vol-regime-winners
                                      found supertrend's calm flips earn 3x the rest, a split nobody had asked for)

A candidate (results/BACKFILL.md, its first table): all four periods 1Y / 3Y / 5Y / 10Y finished with a total R
above 0, and at least archive.rule's min_trades from 3Y on. A version on the small-sample route (research/waiting.py `small_pass`:
30-99 trades on 10Y, 3Y / 5Y / 10Y above 0, its win rate beating its own break-even win rate; owner, 2026-10-18) gets
the same jobs. The research worker writes the two job files into
control/jobs/ (every 10 minutes, beside the knowledge results); the jobs lane runs them on the next free cores and
the Lab publishes the files with their answers (results/jobs/). A version already covered is skipped: an auto file
of that name, or any job of the same kind naming it (placebo; a backtest with `costs:`), so an agent's own job
counts. Nothing is ever rewritten: a job file stays as the record of what was asked.

switch_better (owner, 2026-10-09; CLAUDE.md task F): once a newer version's two jobs have answered, the Lab applies
"a better version replaces the older one" itself: pin the newer, prune the older, and a draft entry in
knowledge/worked.md -> Improvements that worked (the Executor adds only the why). "Better" is the swing score
(T-120, owner 2026-10-12: on at once, no shadow step; the gate decide.switch_better): a score in 3Y and 5Y not lower by more than tol (0.05),
a 10Y paired gain at equal swing >= 1.3 se, >= 100 trades, total > 0 and the cost guard in each, from the versions'
daily R (the backfill cells' trade logs in data/research/backfill/); `objective: total` in control/evolution.yaml
= the old rule (`better`: a higher total in 3Y, 5Y and 10Y, R a trade not lower on 10Y).
"""
from __future__ import annotations

import logging
import re
from datetime import date
from pathlib import Path

import yaml

from ..archive import CELL, PERIODS, ROW, _cell, rule

log = logging.getLogger("tradelab.candidates")
STRESS_X = 3                     # the stress multiplies the model's slippage (index_orb's break-even was ~3-4x)
JOB_PERIODS = ["5Y", "10Y"]
# the job's own names start rg_ (Inventor, 2026-10-17): a family that already has `sma_d` or `mom_d` (golden_master v10,
# keltner_d1_trend v4) had its split refused ("already exists in ...")
REGIME_INDICATORS = {"rg_vr_fast": {"fn": "atr", "length": 14}, "rg_vr_slow": {"fn": "atr", "length": 100},
                     "rg_sma_d": {"fn": "sma", "length": 200, "tf": "D1"},
                     "rg_mom_d": {"fn": "roc", "length": 252, "tf": "D1"}}
# d1_mom12_with (Inventor, 2026-10-17): the trade on the side of the 12-month return; trend-mom12-gate found the
# trades against it earn ~0 for supertrend, keltner_breakout and the gold breakouts, so every candidate is asked
REGIME_FILTERS = {"vol_calm": "rg_vr_fast < 0.9 * rg_vr_slow", "vol_expanding": "rg_vr_fast > 1.1 * rg_vr_slow",
                  "d1_uptrend": "close > rg_sma_d", "d1_mom12_with": {"long": "rg_mom_d > 0", "short": "rg_mom_d < 0"}}
MAX_RUNS = 200                   # jobs.parse refuses a bigger job


def candidates(root: Path) -> list[str]:
    """family@vN of every version profitable in all four backfill periods (results/BACKFILL.md)."""
    root = Path(root)
    bf = root / "results" / "BACKFILL.md"
    mt = rule(root)["proof_trades"]
    out, seen = [], False
    for line in (bf.read_text(encoding="utf-8").splitlines() if bf.exists() else []):
        m = ROW.match(line)
        if not m:
            if line.startswith("## ") and seen:
                break                                    # only the first table
            continue
        seen = True
        cells = [CELL.search(c) for c in m["cells"].split("|")]
        if len(cells) < len(PERIODS) or not all(cells[:len(PERIODS)]):
            continue                                     # a period not finished
        ok = all(float(c["t"]) > 0 and (p == "1Y" or int(c["n"]) >= mt) for p, c in zip(PERIODS, cells))
        if ok and (root / "strategies" / m["fam"] / f"v{m['v']}.tsf.yaml").exists():
            out.append(f"{m['fam']}@v{m['v']}")
    return out


def _covered(root: Path) -> dict[str, set[str]]:
    """{"placebo": versions with a placebo job, "stress": versions with a cost-stressed backtest}."""
    out = {"placebo": set(), "stress": set(), "regime": set()}
    for p in sorted((Path(root) / "control" / "jobs").glob("*.yaml")):
        try:
            doc = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        except (OSError, yaml.YAMLError):
            continue
        names = doc.get("strategies") or doc.get("target") or []
        names = {names} if isinstance(names, str) else set(names)
        if doc.get("job") == "placebo":
            out["placebo"] |= names
        elif doc.get("job") == "backtest" and doc.get("costs"):
            out["stress"] |= names
        elif doc.get("job") == "filter" and "vol_calm" in (doc.get("filters") or {}):
            out["regime"] |= names
    return out


def _stressed(root: Path, symbols: list[str]) -> dict[str, dict]:
    costs = (yaml.safe_load((Path(root) / "config" / "costs.yaml").read_text(encoding="utf-8")) or {}).get("symbols") or {}
    out = {}
    for s in symbols:
        slip = float((costs.get(s) or {}).get("slippage") or 0)
        if slip > 0:
            out[s] = {"slippage": round(slip * STRESS_X, 10)}
    return out


def _regime_versions(root: Path, names: list[str]) -> set[str]:
    """The candidates worth a regime split: per family its pinned candidates, else its newest one, never a pruned one."""
    p = Path(root) / "control" / "portfolio.yaml"
    try:
        fams = (yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("families") or {}
    except (OSError, yaml.YAMLError):
        fams = {}
    by: dict[str, list[int]] = {}
    for n in names:
        fam, ver = n.split("@v")
        e = fams.get(fam) if isinstance(fams.get(fam), dict) else {}
        if f"v{ver}" not in (e.get("prune") or []):
            by.setdefault(fam, []).append(int(ver))
    out = set()
    for fam, vers in by.items():
        pins = {int(str(v).lstrip("v")) for v in ((fams.get(fam) or {}).get("pin") or [])} & set(vers)
        out |= {f"{fam}@v{v}" for v in (pins or {max(vers)})}
    return out


def _regime_job(name: str, sdoc: dict, syms: list[str]) -> dict | None:
    """The regime split of `name`, on 5Y and 10Y when it fits in MAX_RUNS runs, else 10Y alone, else None."""
    tracks = len(syms) * len((sdoc.get("market") or {}).get("timeframes") or [])
    for periods in (JOB_PERIODS, JOB_PERIODS[-1:]):
        if 0 < tracks * len(periods) * (1 + 2 * len(REGIME_FILTERS)) <= MAX_RUNS:
            return {"job": "filter", "question": f"Does {name} earn more in a calm or an expanding volatility regime, "
                                                 f"with the daily trend up, or with the 12-month return?",
                    "strategies": [name], "periods": list(periods), "indicators": REGIME_INDICATORS,
                    "filters": REGIME_FILTERS}
    return None


def kept_versions(root: Path) -> list[str]:
    """family@vN of every version archive.judge keeps (years, 3x slippage, 6 months, periods), candidate or not."""
    from .gate import judged, read
    return [n for n, (verdict, _) in judged(root, read(root)).items()
            if verdict == "keep" and (Path(root) / "strategies" / n.split("@v")[0] / f"v{n.split('@v')[1]}.tsf.yaml").exists()]


def write_jobs(root: Path) -> list[str]:
    """Write the missing placebo, stress and regime jobs of every candidate, and the stress job of every other version
    archive.judge keeps (T-211: the gate's 3x-slippage check must not rest on the normal run); returns the job ids written."""
    from ..symbols import active_symbols, is_active
    root = Path(root)
    jdir = root / "control" / "jobs"
    covered = _covered(root)
    active = active_symbols(root)
    names = candidates(root)
    from .waiting import small_passers                    # the small-sample route (owner, 2026-10-18): the same two tests
    names += [n for n in small_passers(root) if n not in names]
    split = _regime_versions(root, names)
    cand = set(names)
    names += [n for n in kept_versions(root) if n not in cand]          # kept, not a candidate: its stress job only
    written = []
    for name in names:
        fam, ver = name.split("@v")
        sdoc = yaml.safe_load((root / "strategies" / fam / f"v{ver}.tsf.yaml").read_text(encoding="utf-8")) or {}
        syms = [s for s in (sdoc.get("market") or {}).get("symbols") or [] if is_active(s, active)]
        why = (f"# Written by the Lab (research/candidates.py; owner, 2026-10-06): {name} is profitable in every\n"
               f"# backfill period (results/BACKFILL.md), a candidate for a good strategy, so it is tested at once.\n")
        jobs = []
        if name in cand and name not in covered["placebo"]:
            jobs.append((f"auto-placebo-{fam}-v{ver}", {
                "job": "placebo", "question": f"Does {name}'s direction beat a random direction at the same moments "
                                              f"and distances?",
                "strategies": [name], "periods": JOB_PERIODS, "draws": 2000,
                "timing": True}))                                 # the random-moment placebo too (audit A-32)
        stress = _stressed(root, syms)
        if name not in covered["stress"] and stress:
            jobs.append((f"auto-stress-{fam}-v{ver}", {
                "job": "backtest", "question": f"Does {name} keep its result at {STRESS_X} times the model's slippage?",
                "strategies": [name], "periods": JOB_PERIODS, "costs": stress}))
        regime = _regime_job(name, sdoc, syms) if name in cand else None
        if name not in covered["regime"] and name in split and regime:
            jobs.append((f"auto-regime-{fam}-v{ver}", regime))
        for jid, doc in jobs:
            p = jdir / f"{jid}.yaml"
            if p.exists():
                continue
            jdir.mkdir(parents=True, exist_ok=True)
            p.write_text(why + yaml.safe_dump(doc, sort_keys=False, allow_unicode=True), encoding="utf-8")
            written.append(jid)
    if written:
        log.info("candidates: jobs written %s", written)
    return written


# ---------------- the Lab switches to a better version by itself (owner, 2026-10-09) ----------------
P_MAX = 0.05                     # the placebo's p on 5Y and 10Y (CLAUDE.md task F)
JUDGED = ("3Y", "5Y", "10Y")


def backfill_cells(root: Path) -> dict[tuple[str, int], dict]:
    """{(family, version): {period: {t, n, m, h}}} from results/BACKFILL.md's first table (finished cells only)."""
    bf = Path(root) / "results" / "BACKFILL.md"
    out, seen = {}, False
    for line in (bf.read_text(encoding="utf-8").splitlines() if bf.exists() else []):
        m = ROW.match(line)
        if not m:
            if line.startswith("## ") and seen:
                break
            continue
        seen = True
        out[(m["fam"], int(m["v"]))] = {p: _cell(c.strip()) for p, c in zip(PERIODS, m["cells"].split("|"))}
    return out


def better(new: dict, old: dict, min_trades: int) -> tuple[bool, str]:
    """The old rule, under `objective: total` only (the score rule is better_score, T-120; owner 2026-10-10 and 2026-10-11): on >= min_trades in
    each of 3Y, 5Y and 10Y (both versions) the newer version's total R is higher in all three, and its R a trade is not
    lower on 10Y (the longest sample). The exact mean (total / trades), not the rounded one."""
    for p in JUDGED:
        a, b = new.get(p), old.get(p)
        if not a or not b:
            return False, f"{p} is not finished"
        if a["n"] < min_trades or b["n"] < min_trades:
            return False, f"{p} has under {min_trades} trades"
        if not a["t"] > b["t"]:
            return False, f"{p} total R is not higher ({a['t']:+.1f}R vs {b['t']:+.1f}R)"
    a10, b10 = new["10Y"]["t"] / new["10Y"]["n"], old["10Y"]["t"] / old["10Y"]["n"]
    if not a10 >= b10:
        return False, f"10Y R a trade is lower ({a10:+.3f} vs {b10:+.3f})"
    return True, "higher total R in 3Y, 5Y and 10Y, R a trade not lower on 10Y"


def objective(root: Path) -> str:
    """control/evolution.yaml `objective`: "score" (T-120, the default) or "total" (the way back)."""
    try:
        doc = yaml.safe_load((Path(root) / "control" / "evolution.yaml").read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        doc = {}
    return "total" if str(doc.get("objective") or "score") == "total" else "score"


def period_cells(data: Path, fam: str, ver: int, period: str) -> list[dict]:
    """One version's done backfill cells of a period under the current cost model (data/research/backfill/)."""
    from ..backtest.engine import COSTS_V
    import json
    d = Path(data) / "research" / "backfill" / fam / f"v{ver}"
    out = []
    for p in sorted(d.glob(f"*_{period}.json")) if d.is_dir() else []:
        if p.stem.count("_") != 2:                                # a kept old result: <name>.costs_vN.json
            continue
        try:
            c = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if int(c.get("costs_v") or 1) >= COSTS_V:
            out.append(c)
    return out


def version_period(data: Path, fam: str, ver: int, period: str) -> dict | None:
    """One version's period over all its done tracks under the current cost model: {n, total, cost_r, series, tracks}
    (series = the daily R, evolver/score.py); None without a cell or when a cell has no trade log."""
    from ..evolver.score import cell_series, combine, dedup_cells
    n, total, cost, series, k = 0, 0.0, 0.0, [], 0
    raw = period_cells(data, fam, ver, period)
    for c0, c in zip(raw, dedup_cells(raw)[0]):          # the same trade on two tracks counts once
        if c is not c0:                                  # trades dropped: the cell's R and cost follow its log
            f = c.get("trade_fields") or ["open", "exit", "side", "r"]
            c = {**c, "r": sum(float(t[f.index("r")]) for t in c["trade_log"])}
        sr = cell_series(c)
        if sr is None:
            return None
        k, n, total = k + 1, n + int(c.get("trades") or 0), total + float(c.get("r") or 0.0)
        cost += float(c.get("cost_r") or 0.0) * int(c.get("trades") or 0)
        series.append(sr)
    if not k:
        return None
    return {"n": n, "total": total, "cost_r": cost / n if n else None, "series": combine(series), "tracks": k}


def better_score(data: Path, fam: str, new: int, old: int) -> tuple[bool, str, dict]:
    """The score rule (decide.switch_better) for two versions of a family: (ok, why, numbers)."""
    from ..evidence import gate
    per = {p: {"new": version_period(data, fam, new, p), "old": version_period(data, fam, old, p)} for p in JUDGED}
    ver = gate("decide.switch_better").test(family=fam, subject=f"{fam}@v{new} over v{old}", record=False, periods=per)
    return bool(ver), ver.why, dict(ver.num)


def _judged(c: dict, min_trades: int) -> bool:
    """A version the rule can judge: 3Y, 5Y and 10Y finished, each on >= min_trades."""
    return all(c.get(p) and c[p]["n"] >= min_trades for p in JUDGED)


def gates(root: Path, fam: str, ver: int) -> tuple[str, dict]:
    """The newer version's placebo and stress answers (results/jobs/auto-*): ("ok" | "waiting" | "failed", numbers)."""
    jobs = Path(root) / "results" / "jobs"
    name = f"{fam}@v{ver}"
    num: dict = {"p": {}, "stress": {}}
    pl, st = jobs / f"auto-placebo-{fam}-v{ver}.md", jobs / f"auto-stress-{fam}-v{ver}.md"
    if not pl.exists() or not st.exists():
        return "waiting", num
    for ln in pl.read_text(encoding="utf-8").splitlines():
        m = re.match(rf"^\| {re.escape(name)} \| (5Y|10Y) \|.*\| (\d\.\d+) \| [^|]+\|\s*$", ln)
        if m:
            num["p"][m[1]] = float(m[2])
    section = st.read_text(encoding="utf-8").split("## By strategy and period", 1)[-1].split("\n## ", 1)[0]
    for ln in section.splitlines():
        m = re.match(rf"^\| {re.escape(name)} \| base \| (5Y|10Y) \| (\d+) \| ([+-]\d+\.\d+) \|", ln)
        if m:
            num["stress"][m[1]] = float(m[3])
    if set(num["p"]) != {"5Y", "10Y"} or set(num["stress"]) != {"5Y", "10Y"}:
        return "waiting", num
    ok = all(v <= P_MAX for v in num["p"].values()) and all(v > 0 for v in num["stress"].values())
    return ("ok" if ok else "failed"), num


def _rule_pins(root: Path) -> set[tuple[str, int]]:
    """(family, version) pairs the rule already pinned: worked.md's `#### <family> vN over vM` entries. Any
    other pin was chosen by hand (the owner) and is never switched away from."""
    p = Path(root) / "knowledge" / "worked.md"
    text = p.read_text(encoding="utf-8") if p.exists() else ""
    return {(m[1], int(m[2])) for m in re.finditer(r"(?m)^#### ([a-z0-9_]+) v(\d+) over v\d+", text)}


def _fmt(c: dict) -> str:
    return f"{c['m']:+.2f} ±{c['h']:.2f}"


def _change(c) -> str:
    """One `lineage.changes` item: {path, from, to} as `path: from -> to`, anything else as it is."""
    if isinstance(c, dict) and "path" in c:
        return f"{c['path']}: {c.get('from')} → {c.get('to')}"
    return str(c)


def _entry(root: Path, fam: str, new: int, olds: list[int], cells, num, today, why: str | None = None) -> str:
    """The draft Improvements-that-worked entry (the Executor writes only the why and the lesson)."""
    old = max(olds)
    doc = yaml.safe_load((Path(root) / "strategies" / fam / f"v{new}.tsf.yaml").read_text(encoding="utf-8")) or {}
    meta = doc.get("meta") if isinstance(doc.get("meta"), dict) else {}
    lin = meta.get("lineage") or doc.get("lineage") or {}
    lin = lin if isinstance(lin, dict) else {}
    changes = lin.get("changes")
    what = "; ".join(_change(c) for c in changes) if isinstance(changes, list) and changes else "(the version records no changes)"
    a, b = cells[(fam, new)], cells[(fam, old)]
    before_after = "; ".join(f"{p} {_fmt(b[p])} → {_fmt(a[p])}" for p in ("3Y", "5Y"))
    return (f"#### {fam} v{new} over v{old} · {today.isoformat()}\n"
            f"- **What changed:** {what}\n"
            f"- **Before → after (R a trade, after costs):** {before_after}; 10Y {_fmt(b['10Y'])} on {b['10Y']['n']:,} trades → "
            f"{_fmt(a['10Y'])} on {a['10Y']['n']:,} (10Y total {b['10Y']['t']:+.1f}R → {a['10Y']['t']:+.1f}R). Placebo p "
            f"{num['p']['5Y']:.3f} (5Y) / {num['p']['10Y']:.3f} (10Y); at {STRESS_X}× slippage 5Y {num['stress']['5Y']:+.1f}R, "
            f"10Y {num['stress']['10Y']:+.1f}R.\n"
            + (f"- **The rule's numbers (swing score, T-120):** {why}\n" if why else "") +
            f"- **Why it worked:** TODO (Executor)\n"
            f"- **Built by:** {lin.get('origin', 'unknown')}; switched by the Lab, by the rule (CLAUDE.md task F), "
            f"{today.isoformat()}.\n")


def _worked_add(root: Path, entry: str) -> bool:
    """The entry at the top of Improvements that worked (newest first); False when the file has no such section."""
    p = Path(root) / "knowledge" / "worked.md"
    text = p.read_text(encoding="utf-8")
    head = text.find("## Improvements that worked")
    if head < 0:
        return False
    end = text.find("\n## ", head + 1)
    end = len(text) if end < 0 else end
    first = text.find("\n#### ", head, end)
    at = first + 1 if first >= 0 else end + 1
    p.write_text(text[:at] + entry + ("\n" if at < len(text) else "") + text[at:], encoding="utf-8")
    return True


def switch_better(root: Path, today: date | None = None, data: Path | None = None) -> dict:
    """Apply the rule (CLAUDE.md task F): a newer version that is `better` than an older one in the portfolio, whose
    placebo and stress jobs passed, replaces it (`pin: [vNew], prune: [vOld]`, evolver/portfolio.py), with a draft
    entry in knowledge/worked.md. Returns {"switched": [(family, new, [olds])], "waiting": [(family, new, why)]}:
    "waiting" = better on the numbers but not switched (jobs not answered, a job failed, an older version pinned by hand)."""
    from ..evolver import portfolio as pf
    root, today = Path(root), today or date.today()
    if data is None:
        from ..paths import data_dir
        data = data_dir()
    mt = rule(root)["proof_trades"]
    cells = backfill_cells(root)
    by_score = objective(root) == "score"
    whys: dict = {}

    def beats(fam: str, new: int, o: int) -> bool:
        if not by_score:
            return better(cells[(fam, new)], cells[(fam, o)], mt)[0]
        if not (_judged(cells[(fam, new)], mt) and _judged(cells[(fam, o)], mt)):
            return False                                # the cheap check first: no cell is read for these
        ok, why, _ = better_score(data, fam, new, o)
        whys[(fam, new, o)] = why
        return ok
    out: dict = {"switched": [], "waiting": []}
    try:
        fams = (yaml.safe_load((root / "control" / "portfolio.yaml").read_text(encoding="utf-8")) or {}).get("families") or {}
    except (OSError, yaml.YAMLError):
        return out
    rule_pins = _rule_pins(root)
    for fam, entry in fams.items():
        if not isinstance(entry, dict) or not (root / "strategies" / fam).is_dir():
            continue
        prune = {str(x) for x in entry.get("prune") or []}
        pinned = {str(x) for x in entry.get("pin") or []}
        live = sorted((v for (f, v) in cells if f == fam and f"v{v}" not in prune
                       and (root / "strategies" / fam / f"v{v}.tsf.yaml").exists()), reverse=True)
        for new in list(live):
            if new not in live:
                continue                                                 # replaced by a newer one just now
            older = [o for o in live if o < new]
            beaten = [o for o in older if beats(fam, new, o)]
            if not beaten or any(o not in beaten and _judged(cells[(fam, o)], mt) for o in older):
                continue                       # the biggest total trades (owner, 2026-10-11): beat them all, or none
            state, num = gates(root, fam, new)
            if state != "ok":
                out["waiting"].append((fam, new, "its placebo and stress jobs have not answered yet" if state == "waiting"
                                       else "its placebo or stress test failed: it stays under test"))
                continue
            hand = [o for o in beaten if f"v{o}" in pinned and (fam, o) not in rule_pins]
            for o in hand:
                out["waiting"].append((fam, new, f"better than v{o}, but v{o} is pinned by the owner: not switched"))
            beaten = [o for o in beaten if o not in hand]
            if not beaten:
                continue
            why = whys.get((fam, new, max(beaten)))
            pf.write_switch(root, fam, new, beaten, f"v{new} replaces {', '.join(f'v{o}' for o in beaten)} "
                                                    f"(the Lab, by the {'score' if by_score else 'total'} rule, "
                                                    f"{today.isoformat()})")
            _worked_add(root, _entry(root, fam, new, beaten, cells, num, today, why))
            out["switched"].append((fam, new, beaten))
            live = [v for v in live if v not in beaten]
            log.info("switch: %s v%d replaces %s", fam, new, beaten)
    return out
