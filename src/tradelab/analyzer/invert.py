"""Invert candidates (IDEAS.md I-012, T-22): the BRIEF's INVERT line.

    INVERT  pdh_pdl_sweep@v1 3Y n 638 E -0.31 flip +0.19 (no_manage) | formation x (excess -0.12 ATR) → strategies: …

A strategy version whose backtests (pooled over its tracks, the longest period that holds all of them) are a clear loser
and whose flip still pays after paying the costs twice passes the gate `screen.invert`; a formation whose event
study clearly points the other way passes `screen.invert_formation` until the current study has judged it (the
Formationer tests its inverse whenever the move against the claim passes decide.formation, formations/run.py). Only versions that can be inverted are
judged: as they are (their real R), or without their stop / target moves (their `no_manage` shadow R, the
matching evidence for `tradelab strategy invert --drop-management`). A candidate is a screen result, never a
decision: the Executor (or a research job) writes the inverted family and backtests it as its own candidate.
Nothing here is recorded in the ledger (it runs every few hours); `strategy invert` counts the flip.
"""
from __future__ import annotations

from pathlib import Path

import yaml

PERIOD_ORDER = {"1Y": 1, "3Y": 3, "5Y": 5, "10Y": 10}


def _doc(root: Path, variant: str) -> dict | None:
    fam, _, ver = variant.partition("@v")
    p = Path(root) / "strategies" / fam / f"v{ver}.tsf.yaml"
    try:
        return yaml.safe_load(p.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError):
        return None


INVERT_COLS = ["variant", "period", "mode", "n", "e", "hi", "cost_r", "flip_r", "passed", "why"]


def strategy_candidates(root: Path, data: Path, cells: list[dict], judged: list | None = None, g=None) -> list[dict]:
    """[{variant, period, n, e, hi, flip_r, mode, why}] for the versions that pass `screen.invert`, best first.
    `judged` (a list) gets every version the gate judged, passed or not (results/data/invert.csv, T-29), with
    the flip worked out from the interval's top even when an earlier step stopped the gate. `g`: the gate, when a
    caller judges version by version (the analyzer's run, T-162)."""
    from ..evidence import Sample, gate
    from ..strategy.invert import invertible
    by: dict[tuple[str, str], list[dict]] = {}
    for c in cells:
        if c.get("trade_log") and c.get("period") in PERIOD_ORDER:
            by.setdefault((c["variant"], c["period"]), []).append(c)
    best: dict[str, tuple[str, list[dict]]] = {}
    tracks = {v: max(len(x) for (w, _), x in by.items() if w == v) for v, _ in by}
    for (v, per), cs in by.items():
        # the longest period that holds all of the version's tracks: a 10Y column of one retried track isn't it (T-29)
        if len(cs) == tracks[v] and (v not in best or PERIOD_ORDER[per] > PERIOD_ORDER[best[v][0]]):
            best[v] = (per, cs)
    g = g or gate("screen.invert", root, data)
    out = []
    for v, (per, cs) in sorted(best.items()):
        doc = _doc(root, v)
        mode = invertible(doc) if doc else None
        if mode is None:
            continue
        fields = cs[0].get("trade_fields") or []
        col = fields.index("r" if mode == "as_is" else "no_manage_r") if fields else (3 if mode == "as_is" else 6)
        pts = [(str(t[1]), float(t[col])) for c in cs for t in c["trade_log"] if t[col] is not None]
        n_cost = [(len(c["trade_log"]), c.get("cost_r")) for c in cs]
        if any(x is None for _, x in n_cost) or not pts:
            cost = None                                    # a cell from before T-22 (or costs v1): rerun it first
        else:
            cost = sum(n * x for n, x in n_cost) / max(1, sum(n for n, _ in n_cost))
        ver = g.test(Sample.trades(pts), family=v.split("@")[0], subject=f"invert:{v}", record=False, cost_r=cost)
        if judged is not None:
            hi = ver.num.get("hi")
            flip = ver.num.get("flip_r")
            if flip is None and hi is not None and cost is not None:
                flip = -hi - 2 * cost
            judged.append({"variant": v, "period": per, "mode": mode, "n": len(pts), "e": ver.num.get("e"), "hi": hi,
                           "cost_r": cost, "flip_r": flip, "passed": bool(ver.passed), "why": ver.why})
        if ver.passed:
            out.append({"variant": v, "period": per, "n": len(pts), "e": ver.num.get("e"), "hi": ver.num.get("hi"),
                        "flip_r": ver.num.get("flip_r"), "mode": mode, "why": ver.why})
    return sorted(out, key=lambda x: -(x["flip_r"] or 0))


def formation_candidates(root: Path, data: Path) -> list[dict]:
    """Formations whose event study clearly points against their claim (gate `screen.invert_formation`)."""
    from ..evidence import Sample, gate
    from ..formations.spec import files, load
    from ..formations.study import STUDY_V
    from .stats import Z
    g = gate("screen.invert_formation", root, data)
    out = []
    for p in files(root):
        try:
            f = load(p)
        except Exception:                                   # a broken formation file shows in the Formationer's report
            continue
        r = f.get("results") or {}
        if (f.get("source") or {}).get("type") == "inverted" or r.get("inverse"):
            continue                                        # the Formationer tested its inverse already
        if int(r.get("study_v") or 1) >= STUDY_V:
            continue                                        # judged by the current study: its move against the claim
                                                            # didn't pass decide.formation, so no inverse comes (T-12)
        ci, n, e = r.get("ci") or r.get("ci95"), r.get("events"), r.get("excess_atr")
        if not (isinstance(ci, list) and len(ci) == 2 and n and e is not None):
            continue
        z = Z if r.get("ci") else 1.96                      # `ci`: the 90% interval; `ci95`: results before 2026-09-30
        se = (float(ci[1]) - float(ci[0])) / (2 * z)
        ver = g.test(Sample.measured(int(n), float(e), se, int(n)), family=f"formation:{f['id']}", record=False)
        if ver.passed:
            out.append({"formation": f["id"], "n": int(n), "excess_atr": float(e), "hi": ver.num.get("hi")})
    return sorted(out, key=lambda x: x["excess_atr"])


def judged_csv(rows: list[dict]) -> str:
    """results/data/invert.csv: every version `screen.invert` judged, so a cloud session reads the numbers (T-29)."""
    import csv
    import io
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(INVERT_COLS)
    for r in sorted(rows, key=lambda x: x["variant"]):
        w.writerow([r["variant"], r["period"], r["mode"], r["n"],
                    *("" if r[k] is None else f"{r[k]:.4f}" for k in ("e", "hi", "cost_r", "flip_r")),
                    int(r["passed"]), r["why"]])
    return buf.getvalue()


def brief_line(strats: list[dict], forms: list[dict]) -> str:
    parts = [f"{c['variant']} {c['period']} n {c['n']} E {c['e']:+.2f} flip {c['flip_r']:+.2f}"
             + (" (no_manage)" if c["mode"] == "drop_management" else "") for c in strats[:3]]
    parts += [f"formation {f['formation']} (excess {f['excess_atr']:+.2f} ATR)" for f in forms[:2]]
    more = len(strats) + len(forms) - len(parts)
    if not parts:
        return "INVERT  -"
    tail = " → strategies: `tradelab strategy invert`" if strats else ""
    tail += "; formations: the Formationer judges them (and any inverse) on its next pass" if forms else ""
    return "INVERT  " + " | ".join(parts) + (f" | +{more}" if more > 0 else "") + tail
