"""Each demo trade beside its backtest twin (T-155): does the Trader trade what the Lab proved?

For every strategy version the demo Trader loaded in the last TWIN_DAYS (the hash registry, journal `variants`), each
of its tracks (symbol x timeframe) is backtested over the days the Trader ran it (backtest/run.py `replay`: the same
engine, the Lab's bar cache, never a trial) and the two trade lists are paired:

- by **signal bar** and side (the Trader's signal decision of the trade, `bar_time`; the engine's `signal`), else by
  an entry within one bar of the twin's;
- per pair: the **entry gap** in R (the demo's fill against the twin's, signed so that + is worse for the demo), the
  same exit reason or not, and the **R gap** (demo R - twin R: + the demo did better);
- unpaired both ways: **missed** by the Trader (the twin traded, the demo didn't: a feed gap, a refused order, a
  NOT_EVALUATED track) and **extra** on the Trader (a duplicate, a restart).

A version is "running" from its first load until now when the newest load listed it (its `last_seen` is the newest
of all), else until its last load. A trade still open at the window's end (the twin's END exit) or closing after the
bars the cache holds is left out of both sides. The report never concludes on fewer than MIN_PAIRED pairs
(CLAUDE.md, Never): below it the row says "n < 100: descriptive". At MIN_PAIRED or more, a mean R gap below minus
the version's backtest interval half-width (its 3Y row over all tracks) is flagged: a cost the backtest misses.

    rows, pairs = twin.run(root, data, trades, signals, registry, now, versions=bt_versions)
    results/TWIN.md   twin.report(rows, now)
    results/data/twin.csv  twin.csv_text(pairs)
"""
from __future__ import annotations

import csv
import io
import logging
from datetime import datetime, timedelta, timezone
from pathlib import Path

from .clean import TF_MINUTES, iso, ts
from .stats import summarize

log = logging.getLogger("tradelab.analyzer")
UTC = timezone.utc
TWIN_DAYS = 30                 # the demo days a nightly run replays
MIN_PAIRED = 100               # no conclusion on fewer pairs (CLAUDE.md, Never)
WORST = 5                      # the worst pairs listed per version
HALF_PERIOD = "3Y"             # the backtest row whose interval half-width the R gap is held against
SIGN = {"long": 1, "short": -1}
CSV_COLS = ["variant", "symbol", "tf", "kind", "side", "signal", "demo_id", "demo_in", "twin_in", "demo_px", "twin_px",
            "entry_gap_r", "demo_exit", "twin_exit", "demo_r", "twin_r", "r_gap"]


# ---------------- which versions ran, and when ----------------
def windows(registry: list[dict], now: datetime, days: int = TWIN_DAYS) -> dict[str, tuple[datetime, datetime]]:
    """{family@vN: (from, to)}: the time the Trader ran each version, cut to the last `days`."""
    newest = max((ts(r.get("last_seen")) for r in registry if r.get("last_seen")), default=None)
    out: dict[str, tuple[datetime, datetime]] = {}
    for r in registry:
        a, b = ts(r.get("first_seen")), ts(r.get("last_seen"))
        if a is None or b is None:
            continue
        b = now if b == newest else b
        a = max(a, now - timedelta(days=days))
        if b <= a:
            continue
        old = out.get(r["strategy"])
        out[r["strategy"]] = (min(a, old[0]), max(b, old[1])) if old else (a, b)
    return out


# ---------------- the two sides ----------------
def demo_side(trades: list[dict], signals: list[dict]) -> dict[tuple, list[dict]]:
    """{(variant, symbol, tf): [demo trade]} with each trade's signal bar from its signal decision (None: unknown)."""
    bar = {str(d["position_id"]): ts(d.get("bar_time")) for d in signals if d.get("position_id") and d.get("bar_time")}
    out: dict[tuple, list[dict]] = {}
    for t in trades:
        out.setdefault((t["variant"], t["symbol"], t["tf"]), []).append({**t, "signal": bar.get(str(t["id"]))})
    return out


def twin_side(result: dict) -> list[dict]:
    """The replay's trades as dicts (TRADE_FIELDS + TWIN_FIELDS), its END exits (still open) left out."""
    f = result.get("trade_fields") or []
    rows = [dict(zip(f, t)) for t in result.get("trade_log") or []]
    return [{"t_in": ts(r["open"]), "t_out": ts(r["exit"]), "side": r["side"], "r": r["r"], "exit": r["exit_reason"],
             "px": r.get("fill"), "risk": r.get("risk"), "signal": ts(r.get("signal"))}
            for r in rows if r.get("exit_reason") != "END"]


# ---------------- pairing ----------------
def pair(demo: list[dict], twin: list[dict], tf: str) -> tuple[list[tuple[dict, dict]], list[dict], list[dict]]:
    """(pairs, missed, extra): by signal bar and side first, then by an entry within one bar of the twin's."""
    bar = timedelta(minutes=TF_MINUTES.get(tf, 1))
    free = list(range(len(twin)))
    pairs, extra = [], []
    by_signal = {(t["side"], t["signal"]): i for i, t in enumerate(twin) if t["signal"] is not None}
    later = []
    for d in demo:
        i = by_signal.get((d["side"], d["signal"])) if d["signal"] is not None else None
        if i is not None and i in free:
            free.remove(i)
            pairs.append((d, twin[i]))
        else:
            later.append(d)
    for d in later:                                      # no signal bar known (or none matched): the nearest entry
        near = [i for i in free if twin[i]["side"] == d["side"] and abs(twin[i]["t_in"] - d["t_in"]) <= bar]
        if near:
            i = min(near, key=lambda k: abs(twin[k]["t_in"] - d["t_in"]))
            free.remove(i)
            pairs.append((d, twin[i]))
        else:
            extra.append(d)
    return pairs, [twin[i] for i in free], extra


def entry_gap_r(d: dict, t: dict) -> float | None:
    """The demo's fill against the twin's in the twin's R (+ = the demo paid more)."""
    if d.get("px_in") is None or t.get("px") is None or not t.get("risk"):
        return None
    return SIGN.get(t["side"], 1) * (d["px_in"] - t["px"]) / t["risk"]


# ---------------- one nightly run ----------------
def strategy_file(root: Path, variant: str) -> Path | None:
    fam, _, v = variant.partition("@v")
    p = Path(root) / "strategies" / fam / f"v{v}.tsf.yaml"
    return p if p.exists() else None


def run(root: Path, data: Path, trades: list[dict], signals: list[dict], registry: list[dict], now: datetime,
        versions: list[dict] | None = None, cache=None, replay=None, days: int = TWIN_DAYS) -> tuple[list[dict], list[dict]]:
    """(rows per version, pair rows for twin.csv). `replay(path, symbol, tf, a, b, cache) -> result` defaults to
    backtest/run.py's; `cache` to the analyzer's cache-only bar cache. One track at a time (T-162: little memory)."""
    from ..strategy.spec import load, tracks
    if replay is None:
        from ..backtest.run import replay
    if cache is None:
        from .shadow import _cache
        cache = _cache(Path(data) / "bars")
    half = {v["variant"]: (v["ci_hi"] - v["ci_lo"]) / 2 for v in versions or []
            if v.get("period") == HALF_PERIOD and v.get("ci_hi") is not None and v.get("ci_lo") is not None}
    demo = demo_side(trades, signals)
    rows, out = [], []
    for variant, (a, b) in sorted(windows(registry, now, days).items()):
        path = strategy_file(root, variant)
        if path is None or cache is None:
            continue
        acc = {"variant": variant, "family": variant.split("@")[0], "from": iso(a), "to": iso(b), "tracks": 0,
               "pairs": [], "missed": 0, "extra": 0, "errors": []}
        for symbol, tf in tracks(load(path)):
            end = min(b, cache.covered_until(symbol, a))
            if end <= a:
                continue
            try:
                tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
            except Exception as e:                          # one track's bars must not stop the reports
                log.exception("twin of %s %s %s", variant, symbol, tf)
                acc["errors"].append(f"{symbol} {tf}: {type(e).__name__}")
                continue
            ds = [d for d in demo.get((variant, symbol, tf), []) if a <= d["t_in"] and d["t_out"] <= end]
            ps, missed, extra = pair(ds, tw, tf)
            acc["tracks"] += 1
            acc["missed"] += len(missed)
            acc["extra"] += len(extra)
            for d, t in ps:
                g = entry_gap_r(d, t)
                acc["pairs"].append({"r_gap": d["r"] - t["r"], "same_exit": d["exit"].removeprefix("OFFLINE_") == t["exit"],
                                     "entry_gap_r": g, "row": (d, t)})
                out.append(_csv_row(variant, symbol, tf, "pair", d, t, g))
            out += [_csv_row(variant, symbol, tf, "missed", None, t, None) for t in missed]
            out += [_csv_row(variant, symbol, tf, "extra", d, None, None) for d in extra]
        rows.append(_summary(acc, half.get(variant)))
    return rows, out


def _summary(acc: dict, half: float | None) -> dict:
    ps = acc.pop("pairs")
    s = summarize([p["r_gap"] for p in ps])
    gaps = [p["entry_gap_r"] for p in ps if p["entry_gap_r"] is not None]
    n = len(ps)
    worse = n >= MIN_PAIRED and half is not None and s["e"] is not None and s["e"] < -half
    worst = sorted(ps, key=lambda p: p["r_gap"])[:WORST]
    return {**acc, "paired": n, "gap_e": s["e"], "gap_lo": s["ci_lo"], "gap_hi": s["ci_hi"],
            "entry_gap_r": sum(gaps) / len(gaps) if gaps else None,
            "same_exit": sum(p["same_exit"] for p in ps) / n if n else None, "half": half,
            "verdict": "n < 100: descriptive" if n < MIN_PAIRED else ("WORSE than its backtest" if worse else "within"),
            "worst": [_worst(p) for p in worst]}


def _worst(p: dict) -> dict:
    d, t = p["row"]
    return {"id": d["id"], "symbol": d["symbol"], "tf": d["tf"], "side": d["side"], "in": iso(d["t_in"]),
            "demo_r": d["r"], "twin_r": t["r"], "r_gap": p["r_gap"], "demo_exit": d["exit"], "twin_exit": t["exit"]}


def _csv_row(variant, symbol, tf, kind, d, t, g) -> dict:
    x = d or t
    return {"variant": variant, "symbol": symbol, "tf": tf, "kind": kind, "side": x["side"], "signal": iso(x.get("signal")),
            "demo_id": d["id"] if d else None, "demo_in": iso(d["t_in"]) if d else None,
            "twin_in": iso(t["t_in"]) if t else None, "demo_px": d.get("px_in") if d else None,
            "twin_px": t.get("px") if t else None, "entry_gap_r": g, "demo_exit": d["exit"] if d else None,
            "twin_exit": t["exit"] if t else None, "demo_r": d["r"] if d else None, "twin_r": t["r"] if t else None,
            "r_gap": d["r"] - t["r"] if d and t else None}


# ---------------- the report ----------------
def _n(x, f="{:+.3f}") -> str:
    return "-" if x is None else f.format(x)


def report(rows: list[dict], now: datetime) -> str:
    lines = [f"# TWIN {iso(now)}", "",
             f"Each demo trade beside its backtest twin, the last {TWIN_DAYS} days (analyzer/twin.py, docs/REPORTS.md). "
             "R gap = demo R - twin R (+ the demo did better); entry gap in R, + the demo paid more. "
             f"Under {MIN_PAIRED} pairs nothing is concluded. Pairs, missed and extra trades: data/twin.csv.", ""]
    if not rows:
        return "\n".join(lines + ["(no version ran on the demo in the window, or no bars cover it)", ""])
    lines += ["| version | tracks | paired | missed | extra | R gap (CI) | entry gap R | same exit | verdict |",
              "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        ci = f"{_n(r['gap_e'])} ({_n(r['gap_lo'])} .. {_n(r['gap_hi'])})" if r["paired"] else "-"
        same = "-" if r["same_exit"] is None else f"{100 * r['same_exit']:.0f}%"
        lines.append(f"| {r['variant']} | {r['tracks']} | {r['paired']} | {r['missed']} | {r['extra']} | {ci} | "
                     f"{_n(r['entry_gap_r'])} | {same} | {r['verdict']} |")
    for r in rows:
        if not r["worst"] and not r["errors"]:
            continue
        lines += ["", f"## {r['variant']} ({r['from'][:10]} .. {r['to'][:10]})"]
        if r["half"] is not None:
            lines.append(f"Backtest {HALF_PERIOD} interval half-width: {r['half']:.3f}R a trade.")
        for w in r["worst"]:
            lines.append(f"- {w['in']} {w['symbol']} {w['tf']} {w['side']}: demo {w['demo_r']:+.2f}R ({w['demo_exit']}), "
                         f"twin {w['twin_r']:+.2f}R ({w['twin_exit']}), gap {w['r_gap']:+.2f}R")
        for e in r["errors"]:
            lines.append(f"- not replayed: {e}")
    return "\n".join(lines) + "\n"


def csv_text(pairs: list[dict]) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=CSV_COLS, lineterminator="\n")
    w.writeheader()
    for p in pairs:
        w.writerow({k: (round(v, 6) if isinstance(v, float) else v) for k, v in p.items()})
    return buf.getvalue()
