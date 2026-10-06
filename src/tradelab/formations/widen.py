"""More data for an inconclusive formation (owner, 2026-10-06): a verdict `needs_more_data` that the full 10 years
couldn't settle (inconclusive, or too few events) gets ONE widened copy, `formations/<id>_wide.yaml`: the same
detection and claim on more of our symbols and on the neighbouring timeframes, so it has more events. Time adds
none: the test already reads every bar before the holdout.

How it widens (each choice keeps the claim the same claim):
    symbols     every active symbol (control/symbols.yaml) whose M1 history is on the PC (data/bars/), unless an
                archived formation has the same `detect`: then that wider version was already tested and failed,
                and the symbols stay
    timeframes  each one's neighbours on M15 / M30 / H1 / H4 where the claim's horizon is 3 to 50 bars; a
                `timing` formation (a calendar event) keeps its own: another timeframe adds no events
    horizon     a horizon in bars on one timeframe becomes the same time (`horizon: "120h"`), so it means the
                same span on every timeframe

The copy is `untested`, so the Formationer tests it like any formation: a new trial in the FDR total (honest: a
wider test is a new test). It is never widened again, and an original whose copy has a verdict is listed by
`tradelab archive suggest` as superseded. widen_all() runs in the research worker every 10 minutes (beside the
knowledge results and the candidates' jobs); the Lab publishes formations/ with its results.
"""
from __future__ import annotations

import copy
import logging
import tempfile
from datetime import date
from pathlib import Path

import yaml

from .spec import TF_MIN, detect_doc, horizon, load

log = logging.getLogger("tradelab.formations")
SUFFIX = "_wide"
LADDER = ("M15", "M30", "H1", "H4")
MIN_BARS, MAX_BARS = 3, 50


def due(f: dict) -> bool:
    """An inconclusive verdict that time can't settle, on a formation that may still be widened."""
    why = str((f.get("results") or {}).get("why") or "")
    src = (f.get("source") or {}).get("type")
    return (f.get("status") == "needs_more_data" and src not in ("inverted", "widened")
            and not str(f.get("id", "")).endswith(SUFFIX) and not (f.get("results") or {}).get("error")
            and (why.startswith("inconclusive") or "events <" in why))


def _span_min(f: dict) -> float | None:
    """The claim's horizon in minutes (None: in bars on several timeframes, so no single span)."""
    from ..strategy.series import parse_duration
    dur, bars = horizon(f)
    if dur:
        return parse_duration(dur)
    tfs = f["market"]["timeframes"]
    return bars * TF_MIN[tfs[0]] if len(tfs) == 1 and tfs[0] in TF_MIN else None


def _duration(minutes: float) -> str:
    m = int(round(minutes))
    return f"{m // 1440}d" if m % 1440 == 0 else f"{m // 60}h" if m % 60 == 0 else f"{m}m"


def widen_doc(f: dict, active: list[str], archived_detects: list) -> dict | None:
    """The widened copy of `f`, or None when nothing can be added."""
    market = f["market"]
    syms = list(market["symbols"])
    if f.get("detect") not in archived_detects:
        syms += [s for s in active if s not in syms]
    tfs = list(market["timeframes"])
    span = _span_min(f)
    if f.get("kind") != "timing" and span:
        for tf in list(tfs):
            if tf not in LADDER:
                continue
            i = LADDER.index(tf)
            for nb in LADDER[max(0, i - 1):i + 2]:
                if nb not in tfs and MIN_BARS <= span / TF_MIN[nb] <= MAX_BARS:
                    tfs.append(nb)
    tfs = sorted(tfs, key=lambda t: TF_MIN.get(t, 0))
    if sorted(syms) == sorted(market["symbols"]) and tfs == sorted(market["timeframes"], key=lambda t: TF_MIN.get(t, 0)):
        return None
    w = copy.deepcopy({k: v for k, v in f.items() if k not in ("status", "results")})
    w["id"], w["name"] = f"{f['id']}{SUFFIX}", f"{f['name']} (widened)"
    w["market"] = {**market, "symbols": syms, "timeframes": tfs}
    if span and f["claim"].get("horizon_bars") is not None:
        claim = {k: v for k, v in f["claim"].items() if k != "horizon_bars"}
        w["claim"] = {"horizon": _duration(span), **claim}
    added = [s for s in syms if s not in market["symbols"]] + [t for t in tfs if t not in market["timeframes"]]
    w["source"] = {"type": "widened", "ref": f["id"],
                   "summary": f"{f['id']} on more data: + {', '.join(added)} (its own test was inconclusive on the full "
                              f"10 years: {(f.get('results') or {}).get('why', '')}). Written by the Formationer "
                              f"{date.today()}, tested like any formation."}
    w["status"] = "untested"
    return w


def _valid(root: Path, w: dict) -> bool:
    """The widened copy compiles on every new track (the strategy validator, as the Formationer runs it)."""
    from ..strategy.validate import validate_file
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "wide.tsf.yaml"
        p.write_text(yaml.safe_dump(detect_doc(w), sort_keys=False), encoding="utf-8")
        errs = validate_file(p, root=root).errors
    if errs:
        log.warning("formation %s: not widened, it doesn't compile: %s", w["id"], errs[0])
    return not errs


def with_bars(root: Path, data: Path | None = None) -> list[str]:
    """Active symbols whose M1 history is downloaded (data/bars/<broker>/<symbol>/M1/): a symbol still being
    downloaded would test on nothing."""
    from ..symbols import active_symbols
    bars = Path(data or Path(root) / "data") / "bars"
    have = {d.parent.name for d in bars.glob("*/*/M1") if any(d.iterdir())} if bars.is_dir() else set()
    return sorted(s for s in active_symbols(root) if s in have)


def widen_all(root: Path, data: Path | None = None) -> list[str]:
    """Write the widened copy of every formation due one; returns the ids written."""
    root = Path(root)
    fdir = root / "formations"
    adir = fdir / "archive"
    archived = [load(p).get("detect") for p in sorted(adir.glob("*.yaml"))] if adir.is_dir() else []
    active = with_bars(root, data)
    if not active:
        return []                                    # no bar history here (a cloud checkout): the Lab widens
    written = []
    for p in sorted(fdir.glob("*.yaml")):
        f = load(p)
        wid = f"{f.get('id')}{SUFFIX}"
        if not due(f) or (fdir / f"{wid}.yaml").exists() or (adir / f"{wid}.yaml").exists():
            continue
        w = widen_doc(f, active, archived)
        if w is None or not _valid(root, w):
            continue
        head = (f"# Written by the Formationer (formations/widen.py): {f['id']} on more symbols and timeframes,\n"
                f"# because its own test was inconclusive on the full 10 years. Tested like any formation.\n")
        (fdir / f"{wid}.yaml").write_text(head + yaml.safe_dump(w, sort_keys=False, default_flow_style=None, width=110,
                                                                allow_unicode=True), encoding="utf-8")
        written.append(wid)
    if written:
        log.info("formations widened: %s", written)
    return written
