"""The comparison page (PLAN.md direction 9 part 2, owner 2026-10-12) → results/COMPARE.md, results/data/compare.csv.

Every version that matters now (the trading version of each enabled family, and every candidate: profitable in all
four backfill periods, research/candidates.py) against its yardstick, so a drift result is not counted as an edge:

    a long-only version   against holding its symbol (results/data/baselines.csv, research/baselines.py): per track
                          and period, the version's swing score and worst drawdown in days of swing beside holding's
                          (and the best long-only trend rule's score). Scores compare at equal swing (I-024): a
                          higher score = more profit for the same daily swing, so the units (R, points) drop out.
    every version         against its random entries: the timing placebo of its placebo job (results/jobs/*.md,
                          `(timing)` rows; audit A-32): does its trigger pick better moments than any moment its
                          filters allow, or does the result come from the filters (a trend, a drift)?

    every version         against luck: of everything we tried, would the best unskilled tries reach it? The
                          Deflated Sharpe and the Reality Check of research/luck.py (results/data/luck.csv, written
                          on the Lab, which holds the trades), shown here per period.

A track's verdict against holding needs its own trades (archive.rule proof_trades, 100) in each of 3Y, 5Y and 10Y
and the hold figure of the same period start (a stale baseline whose periods have not moved yet gives none):
`beats holding` (a higher score in all three), `holding is better` (lower in all three), else `mixed`. The whole
version (`ALL`) is shown for its score only: a basket of symbols has no single yardstick.

Read only: results/data/backtests.csv (the analyzer), results/data/baselines.csv, results/data/luck.csv, results/jobs/*.md,
control/portfolio.yaml, strategies/. Nothing is chosen here, so it adds no trial to the evidence ledger; how the two
books are scored is the owner's (I-023, direction 9 part 4).

    rows(root) -> [row, ...]            one row per version × track × period (and the version's ALL row)
    write(root, now) -> bool            results/COMPARE.md and results/data/compare.csv when their content changed
"""
from __future__ import annotations

import csv
import io
import re
from datetime import datetime, timezone
from pathlib import Path

import yaml

UTC = timezone.utc
PERIODS = ("3Y", "5Y", "10Y")
PLACEBO_PERIODS = ("5Y", "10Y")
P_MAX = 0.05                         # the timing placebo's p (research/jobs.py PLACEBO_P)
TRENDS = ("sma200", "mom12", "mom12v")   # the baselines' long-only trend rules
CSV = Path("results") / "data" / "compare.csv"
MD = Path("results") / "COMPARE.md"
COLS = ("version", "kind", "demo", "symbol", "tf", "period", "start", "n", "score", "dd_sd", "hold_score",
        "hold_dd_sd", "trend_rule", "trend_score", "gain", "note")
TIMING = re.compile(r"^\| (?P<name>[a-z0-9_]+@v\d+) \(timing\) \| (?P<per>\w+) \| (?P<n>\d+) \| (?P<pool>\d+) \| "
                    r"(?P<real>[+-]\d+\.\d+) \| (?P<any>[+-]\d+\.\d+) \| [^|]+\| [^|]+\| (?P<p>\d\.\d+) \|")


# ---------------- what is compared ----------------
def _versions_on_disk(root: Path, fam: str) -> list[int]:
    return sorted(int(m[1]) for p in (Path(root) / "strategies" / fam).glob("v*.tsf.yaml")
                  if (m := re.match(r"v(\d+)\.", p.name)))


def versions(root: Path) -> dict[str, bool]:
    """{"family@vN": on the demo}: each enabled family's trading version, then every candidate not pruned."""
    from .candidates import candidates
    from .sizing import trading_version
    root = Path(root)
    try:
        doc = yaml.safe_load((root / "control" / "portfolio.yaml").read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        doc = {}
    fams = doc.get("families") or {}
    out: dict[str, bool] = {}
    for fam, entry in fams.items():
        if (entry or {}).get("enabled", True) is False:
            continue
        v = trading_version(entry, _versions_on_disk(root, fam))
        if v is not None:
            out[f"{fam}@v{v}"] = True
    for name in candidates(root):
        fam, v = name.split("@v")
        if f"v{v}" not in {str(x) if str(x).startswith("v") else f"v{x}" for x in (fams.get(fam) or {}).get("prune") or []}:
            out.setdefault(name, False)                           # a pruned version was replaced: not compared
    return out


def long_only(root: Path, name: str) -> bool | None:
    """True when the version opens only long (a `short:` side, a mirror included: False; `open:` is the same on every
    track, strategy/spec.py OVERRIDABLE); None when its file can't be read."""
    from ..strategy.spec import SpecError, load
    fam, v = name.split("@v")
    try:
        op = load(Path(root) / "strategies" / fam / f"v{v}.tsf.yaml").get("open") or {}
    except (OSError, SpecError):
        return None
    return op.get("long") is not None and op.get("short") is None


# ---------------- the inputs (results/) ----------------
def _csv(path: Path) -> list[dict]:
    try:
        with path.open(encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    except OSError:
        return []


def _num(x) -> float | None:
    try:
        return None if x in (None, "") else float(x)
    except (TypeError, ValueError):
        return None


def timing(root: Path) -> dict[str, dict[str, dict]]:
    """{"family@vN": {period: {n, real, anytime, p}}} from the `(timing)` rows of results/jobs/*.md; a version's own
    auto-placebo job wins over an agent's job naming it."""
    out: dict[str, dict[str, dict]] = {}
    files = sorted((Path(root) / "results" / "jobs").glob("*.md"), key=lambda p: (p.name.startswith("auto-placebo-"), p.name))
    for p in files:                                               # the auto files last: they overwrite
        try:
            text = p.read_text(encoding="utf-8")
        except OSError:
            continue
        if "(timing)" not in text:
            continue
        for ln in text.splitlines():
            m = TIMING.match(ln)
            if m:
                out.setdefault(m["name"], {})[m["per"]] = {"n": int(m["n"]), "real": float(m["real"]),
                                                          "anytime": float(m["any"]), "p": float(m["p"]),
                                                          "same": m["n"] == m["pool"] and m["real"] == m["any"]}
    return out


def timing_verdict(t: dict[str, dict] | None, min_trades: int) -> str:
    """The version against its random entries, over 5Y and 10Y."""
    if not t or any(p not in t for p in PLACEBO_PERIODS):
        return "no timing placebo yet"
    if all(t[p].get("same") for p in PLACEBO_PERIODS):           # a fixed-time entry: its twin is itself
        return "not measurable: a fixed-time entry"
    if any(t[p]["n"] < min_trades for p in PLACEBO_PERIODS):
        return f"under {min_trades} trades"
    beats = [t[p]["p"] <= P_MAX for p in PLACEBO_PERIODS]
    return ("beats random entries" if all(beats) else
            "no better than random entries: the filters' drift" if not any(beats) else "mixed")


# ---------------- the rows ----------------
def rows(root: Path) -> list[dict]:
    """One row per version × track (and its ALL row) × period, with the hold yardstick on a long-only version's tracks."""
    from ..archive import rule
    root = Path(root)
    bt: dict[str, list[dict]] = {}
    for r in _csv(root / "results" / "data" / "backtests.csv"):
        if r.get("period") in PERIODS:
            bt.setdefault(r["variant"], []).append(r)
    base = {(r["symbol"], r["rule"], r["period"]): r for r in _csv(root / "results" / "data" / "baselines.csv")}
    mt = rule(root)["proof_trades"]
    out = []
    for name, demo in versions(root).items():
        lo = long_only(root, name)
        kind = "drift" if lo else "trading" if lo is False else "?"
        for r in sorted(bt.get(name, []), key=lambda r: (r["symbol"] == "ALL", r["symbol"], r["tf"], PERIODS.index(r["period"]))):
            n = int(float(r.get("n") or 0))
            score, sd, dd = _num(r.get("score")), _num(r.get("sd_day")), _num(r.get("dd"))
            row = {"version": name, "kind": kind, "demo": demo, "symbol": r["symbol"], "tf": r["tf"],
                   "period": r["period"], "start": r.get("start") or "", "n": n, "score": score,
                   "dd_sd": round(dd / sd, 1) if dd is not None and sd else None, "note": ""}
            if n < mt:
                row["note"] = f"n<{mt}"
            if lo and r["symbol"] != "ALL":
                _yardstick(row, base)
            out.append(row)
    return out


def _yardstick(row: dict, base: dict) -> None:
    """Holding the track's symbol (and the best trend rule) over the same period, when its start matches."""
    h = base.get((row["symbol"], "hold", row["period"]))
    if not h or _num(h.get("score")) is None:
        row["note"] = "; ".join(x for x in (row["note"], (h or {}).get("note") or "no baseline") if x)
        return
    if h.get("start") != row["start"]:
        row["note"] = "; ".join(x for x in (row["note"], f"baseline from {h.get('start')}: not this period") if x)
        return
    row["hold_score"], row["hold_dd_sd"] = _num(h["score"]), _num(h.get("dd_sd"))
    trend = [(k, _num(base[(row["symbol"], k, row["period"])].get("score"))) for k in TRENDS
             if (row["symbol"], k, row["period"]) in base]
    trend = [(k, s) for k, s in trend if s is not None]
    if trend:
        row["trend_rule"], row["trend_score"] = max(trend, key=lambda x: x[1])
    if row["score"] is not None:
        row["gain"] = round(row["score"] - row["hold_score"], 3)


def track_verdict(per: dict[str, dict], min_trades: int) -> str:
    """A long-only track against holding over 3Y, 5Y and 10Y."""
    if any(p not in per for p in PERIODS):
        return "a period missing"
    if any(per[p]["n"] < min_trades for p in PERIODS):
        return f"under {min_trades} trades"
    if any(per[p].get("gain") is None for p in PERIODS):
        return "no yardstick"
    up = [per[p]["gain"] > 0 for p in PERIODS]
    return "beats holding" if all(up) else "holding is better" if not any(up) else "mixed"


# ---------------- the page ----------------
def _f(x, fmt: str = "{:.2f}") -> str:
    return "–" if x is None else fmt.format(x)


def report(rws: list[dict], tim: dict, min_trades: int, now: datetime, lk: dict | None = None) -> str:
    by: dict[str, dict[tuple[str, str], dict[str, dict]]] = {}
    for r in rws:
        by.setdefault(r["version"], {}).setdefault((r["symbol"], r["tf"]), {})[r["period"]] = r
    kinds = {r["version"]: (r["kind"], r["demo"]) for r in rws}
    lines = [f"# Strategies against their yardsticks ({now:%Y-%m-%d %H:%M} UTC)", "",
             "PLAN.md direction 9 part 2 (src/tradelab/research/compare.py): each trading version and each candidate "
             "against what it must beat. A **long-only** version (`drift`) against holding its symbol "
             "(results/BASELINES.md); **every** version against its random entries (the timing placebo: the same "
             "filters, stop and exits, entering at any moment). Scores are swing scores (total ÷ (daily sd × √days)): "
             "at equal swing a higher score earns more, so a strategy's R and a symbol's points compare. "
             f"A verdict needs ≥ {min_trades} trades in each period; the periods end where the 6-month holdout begins.", "",
             "## Every version", "",
             "| version | kind | demo | against holding (long-only tracks) | random entries: real vs anytime R, p (5Y · 10Y) | against random entries | against luck |",
             "|---|---|---|---|---|---|---|"]
    for v in by:
        kind, demo = kinds[v]
        hold = "–"
        if kind == "drift":
            vs = [track_verdict(per, min_trades) for (s, _), per in by[v].items() if s != "ALL"]
            judged = {k: vs.count(k) for k in ("beats holding", "mixed", "holding is better") if k in vs}
            hold = (", ".join(f"{k}: {n}" for k, n in judged.items()) + (" (tracks)" if judged else "") if judged else
                    (vs[0] if len(set(vs)) == 1 else "not judged")) if vs else "no tracks"
        t = tim.get(v) or {}
        rnd = " · ".join(f"{t[p]['real']:+.3f} vs {t[p]['anytime']:+.3f}, p {t[p]['p']:.3f}" if p in t else "–"
                         for p in PLACEBO_PERIODS)
        lines.append(f"| {v} | {kind} | {'yes' if demo else ''} | {hold} | {rnd} | {timing_verdict(t, min_trades)} | "
                     f"{luck_summary(lk or {}, v)} |")
    drift = [v for v in by if kinds[v][0] == "drift"]
    lines += ["", "## Long-only versions against holding their symbol", "",
              "Each cell: **the version's score / holding's score · worst drawdown in days of swing, the version's / "
              "holding's**; `trend` = the best long-only trend rule's score (sma200, mom12, mom12v) over the same period.", ""]
    if not drift:
        lines.append("None now.")
    for v in drift:
        lines += [f"### {v}", "", "| track | trades 3Y · 5Y · 10Y | " + " | ".join(PERIODS) + " | verdict |",
                  "|---|---|" + "---|" * len(PERIODS) + "---|"]
        for (s, tf), per in by[v].items():
            ns = " · ".join(str(per[p]["n"]) if p in per else "–" for p in PERIODS)
            if s == "ALL":
                cells = [_f(per[p]["score"]) + f" · dd {_f(per[p]['dd_sd'], '{:.0f}')}" if p in per else "–" for p in PERIODS]
                lines.append(f"| whole version | {ns} | " + " | ".join(cells) + " | no single yardstick |")
                continue
            cells = []
            for p in PERIODS:
                r = per.get(p)
                if not r:
                    cells.append("–")
                elif r.get("hold_score") is None:
                    cells.append(f"{_f(r['score'])} · {r['note'] or 'no baseline'}")
                else:
                    cells.append(f"{_f(r['score'])} / {_f(r['hold_score'])} · dd {_f(r['dd_sd'], '{:.0f}')} / "
                                 f"{_f(r['hold_dd_sd'], '{:.0f}')}"
                                 + (f" · trend {_f(r.get('trend_score'))}" if r.get("trend_score") is not None else ""))
            lines.append(f"| {s} {tf} | {ns} | " + " | ".join(cells) + f" | {track_verdict(per, min_trades)} |")
        lines.append("")
    lines += luck_section(lk or {}, list(by))
    lines += ["", "Numbers: results/data/compare.csv (one row per version × track × period). How a drift book and a "
              "day-trading book are scored together is the owner's (I-023; direction 9 part 4)."]
    return "\n".join(lines) + "\n"


def luck_section(lk: dict, names: list[str]) -> list[str]:
    """The luck table (research/luck.py): each version's Deflated Sharpe over the band of trial counts and its
    Reality Check p among the library and among its family."""
    from .luck import PERIODS as LP
    lines = ["", "## Against luck", "",
             "Of everything we ever backfilled, would the best unskilled tries reach this? (research/luck.py) **DSR** = "
             "the Deflated Sharpe Ratio of the version's trades: P(its Sharpe per trade beats the best of N tries by "
             "luck), N = every family (one idea each) · every try (every version, the evolver's and the jobs' "
             "variants). **p** = the Reality Check's Romano-Wolf p (studentised, stationary bootstrap of the daily "
             "R) among every backfilled version and research-job sweep variant · among its own family's (the count in "
             "brackets: versions and sweep variants). `beats luck` = the DSR bar of "
             "commit.holdout at both N and the library p ≤ 0.05.", ""]
    rows = [(v, p) for v in names for p in LP if (v, p) in lk]
    if not rows:
        return lines + ["Not measured yet (the Lab writes results/data/luck.csv once a day)."]
    lines += ["| version | period | trades | Sharpe/trade | DSR: families · every try (N) | p: library · family (versions) | verdict |",
              "|---|---|---|---|---|---|---|"]
    for v, p in rows:
        r = lk[(v, p)]
        lines.append(f"| {v} | {p} | {r['n']} | {_s(r['sr'], '{:+.3f}')} | {_s(r['dsr_families'])} · "
                     f"{_s(r['dsr_tries'])} ({r['n_families']} · {r['n_tries']}) | {_s(r['library_p'], '{:.3f}')} · "
                     f"{_s(r['family_p'], '{:.3f}')} ({r['library_k']} · {r['family_k']}) | {r['verdict']} |")
    return lines


def luck_summary(lk: dict, v: str) -> str:
    from .luck import summary
    return summary(lk, v)


def _s(x: str | None, fmt: str = "{:.2f}") -> str:
    return "–" if x in (None, "") else fmt.format(float(x))


def csv_text(rws: list[dict]) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=COLS, extrasaction="ignore", lineterminator="\n")
    w.writeheader()
    for r in rws:
        w.writerow({k: ("" if r.get(k) is None else r.get(k)) for k in COLS})
    return buf.getvalue()


def _body(text: str) -> str:
    return text.split("\n", 1)[-1]                                # without the dated title


def write(root: Path, now: datetime | None = None) -> bool:
    """results/COMPARE.md and results/data/compare.csv, only when their content changed (the date aside)."""
    from ..archive import rule
    root, now = Path(root), now or datetime.now(UTC)
    rws = rows(root)
    from .luck import load as luck
    md, data = report(rws, timing(root), rule(root)["min_trades"], now, luck(root)), csv_text(rws)
    pm, pc = root / MD, root / CSV
    try:
        same = _body(pm.read_text(encoding="utf-8")) == _body(md) and pc.read_text(encoding="utf-8") == data
    except OSError:
        same = False
    if same:
        return False
    pc.parent.mkdir(parents=True, exist_ok=True)
    pc.write_text(data, encoding="utf-8", newline="\n")
    pm.write_text(md, encoding="utf-8", newline="\n")
    return True
