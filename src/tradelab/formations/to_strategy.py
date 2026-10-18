"""A formation with a good verdict becomes a strategy by itself (owner, 2026-10-09, I-018; EXECUTOR.md task 4's recipe).

The Lab writes it when a verdict comes in (formations/run.py `apply`) and again every 10 minutes for the verdicts
already there (the research worker), so the Executor no longer does these rows by hand:

    confirmed                            the claim as a strategy: `detect` as the entry, the claim's direction, the
                                         stop of the verdict that confirmed it (1 ATR, or the cost-aware bracket) and
                                         the target at `move_atr`, its session, symbols and timeframes
    edge whose trade fails               the event study passed (a real edge) but the mini-backtest's interval spans 0:
                                         wider exits, a 2-3 ATR stop, a 2R target, the claim's horizon as `max_hold`
    needs_more_data, excess interval     the claim's own trade, only if it would trade >= 100 times in 3 years
    wholly above 0

The file is `strategies/<formation id>_f/v1.tsf.yaml` (a clashing name: the next free one), `lineage.origin:
formation`, `meta.source: formation <id>`, the stop and the target as params with a `tune` block. It must pass our
validator, otherwise it is not written and the formation is listed in results/formations/STRATEGIES.md for the
Executor. Then `{enabled: false}  # from formation <id> <date>` in control/portfolio.yaml (evolver/portfolio.py is
the one writer), and the backfill tests it like any version. A formation gets one strategy per verdict class: a
re-run writes nothing twice. Formations the Lab archived or rejected never get one.
"""
from __future__ import annotations

import logging
import re
import tempfile
from datetime import date
from pathlib import Path

import yaml

from .spec import _base, files, horizon, load, path_of, trade_sides

log = logging.getLogger("tradelab.to_strategy")
MIN_TRADES_3Y = 100                # the third case: it must trade this often in 3 years
EDGE_STOP_ATR = (2.0, 3.0)         # the wider exits of an edge whose 1-ATR trade failed: the stop's bounds ...
EDGE_RR = 2.0                      # ... and the target in R
TUNE_BELOW, TUNE_ABOVE = 0.5, 1.5  # the tune ranges around a value
PAGE = "results/formations/STRATEGIES.md"
CLASSES = ("confirmed", "edge", "more_data")


# ---------------- which formation, which recipe ----------------

def _years(res: dict) -> float:
    m = re.match(r"(\d{4})-(\d\d) \.\. (\d{4})-(\d\d)", str(res.get("period") or ""))
    return max(((int(m[3]) - int(m[1])) * 12 + int(m[4]) - int(m[2])) / 12, 1.0) if m else 10.0


def classify(f: dict) -> tuple[str, str] | None:
    """(recipe class, why) for a formation whose current verdict earns a strategy, else None."""
    from .run import outdated
    res = f.get("results") or {}
    status = f.get("status")
    if not res or res.get("error") or outdated(f):
        return None
    if status == "confirmed":
        return "confirmed", res.get("why") or "confirmed"
    if status != "needs_more_data":
        return None
    bt = res.get("backtest") or {}
    if bt and not bt.get("screen"):
        # the event study passed (decide.formation) and its trade did not confirm: a real edge with the wrong exits
        return "edge", res.get("why") or "edge whose 1-ATR trade fails"
    ci = res.get("ci") or []
    events = int(res.get("events") or 0)
    if len(ci) == 2 and ci[0] is not None and ci[0] > 0 and events / _years(res) * 3 >= MIN_TRADES_3Y:
        return "more_data", res.get("why") or "interval wholly above 0"
    return None


def _round(x: float) -> float:
    return round(float(x), 2)


def exits(f: dict, cls: str) -> tuple[float, float]:
    """(stop ATR, target ATR). A claim's own trade keeps the stop that gave its verdict (1 ATR, or the cost-aware
    bracket when that was better); an edge whose trade failed gets the wider exits."""
    res = f.get("results") or {}
    bt = res.get("backtest") or {}
    br = bt.get("bracket") if isinstance(bt.get("bracket"), dict) else None
    move = float(f["claim"]["move_atr"])
    if cls == "edge":
        lo, hi = EDGE_STOP_ATR
        stop = min(hi, max(lo, float(br["stop_atr"]) if br else lo))
        return _round(stop), _round(max(EDGE_RR * stop, move))
    stop = float(br["stop_atr"]) if br and (br.get("e_r") or -9) > (bt.get("e_r") or -9) else 1.0
    return _round(stop), _round(move)


# ---------------- the strategy file ----------------

def _tune(value: float) -> dict:
    lo, hi = _round(value * TUNE_BELOW), _round(value * TUNE_ABOVE)
    return {"min": lo, "max": hi, "step": max(_round(round((hi - lo) / 4 / 0.05) * 0.05), 0.05)}


def build(f: dict, name: str, cls: str, why: str, today: date) -> dict:
    """The TSF document: the formation's trade (spec.trade_doc) with the stop and target as tunable params."""
    stop, target = exits(f, cls)
    d = _base(f, name, f"From formation {f['id']}, the Lab's recipe for a {_LABEL[cls]} (formations/to_strategy.py).")
    sl, tp = (k if k not in d["params"] else f"f{k}" for k in ("sl_atr", "tp_atr"))
    d["params"].update({sl: stop, tp: target})
    dur, bars = horizon(f)
    d["open"] = {trade: {"trigger": f["detect"][side], "order": {"type": "market"}}
                 for side, trade in trade_sides(f).items()}
    d["open"]["one_position"] = True
    d["close"] = {"stop_loss": {"atr": f"${sl}"}, "take_profit": {"atr": f"${tp}"}}
    d["close"].update({"time_exit": dur} if dur else {"time_exit_bars": bars})
    d["risk"] = {"size": "default"}
    d["evolution"] = {"tune": {sl: _tune(stop), tp: _tune(target)}, "objective": "expectancy_r"}
    res = f.get("results") or {}
    bt = res.get("backtest") or {}
    meta = d["meta"]
    meta.update({"name": f"{f['name']} (as a strategy)", "author": "lab", "created": f"{today}",
                 "source": f"formation {f['id']}", "tags": ["formation", f.get("kind", "formation")]})
    meta["lineage"] = {"parent": None, "origin": "formation", "changes": [], "evidence": {
        "formation": f["id"], "verdict": cls, "why": str(why)[:300],
        "event_study": {"events": res.get("events"), "excess_r": res.get("excess_r"), "ci": res.get("ci"), "q": res.get("q")},
        "mini_backtest": {k: bt.get(k) for k in ("trades", "e_r", "ci") if bt.get(k) is not None},
        "report": res.get("report") or f"results/formations/{f['id']}.md"}}
    return d


_LABEL = {"confirmed": "confirmed formation", "edge": "real edge whose 1-ATR trade failed",
          "more_data": "formation whose interval is above 0 but not yet confirmed"}


def _dump(doc: dict, f: dict, name: str, cls: str, today: date) -> str:
    head = (f"# Written by the Lab from formation {f['id']} ({cls}, {today}); it is not edited: a change is a v2.\n"
            f"# The formation's report: results/formations/{f['id']}.md\n")
    return head + yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=110, default_flow_style=None)


# ---------------- names, what exists ----------------

def _strategy_files(root: Path):
    s = Path(root) / "strategies"
    yield from sorted(s.glob("*/v*.tsf.yaml"))
    yield from sorted(s.glob("archive/*/v*.tsf.yaml"))


def written(root: Path) -> dict[tuple[str, str], str]:
    """{(formation id, class): strategy family} for every strategy the Lab made from a formation, archived too."""
    out = {}
    for p in _strategy_files(root):
        try:
            doc = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        except (OSError, yaml.YAMLError):
            continue
        meta = doc.get("meta") or {}
        src = str(meta.get("source") or "")
        if src.startswith("formation "):
            ev = (meta.get("lineage") or {}).get("evidence") or {}
            out.setdefault((src[len("formation "):], str(ev.get("verdict") or "")), p.parent.name)
    return out


def _taken(root: Path) -> set[str]:
    root = Path(root)
    names = {p.name for p in (root / "strategies").iterdir() if p.is_dir()} if (root / "strategies").is_dir() else set()
    names |= {p.name for p in (root / "strategies" / "archive").iterdir() if p.is_dir()} \
        if (root / "strategies" / "archive").is_dir() else set()
    try:
        pf = yaml.safe_load((root / "control" / "portfolio.yaml").read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        pf = {}
    return names | set(pf.get("families") or {}) | set(pf.get("archived") or [])


def free_name(root: Path, fid: str) -> str:
    taken, n = _taken(root), 1
    name = f"{fid}_f"
    while name in taken:
        n += 1
        name = f"{fid}_f{n}"
    return name


def _validate(root: Path, doc: dict, text: str, name: str) -> list[str]:
    """Our validator on the file in a throw-away strategies/ tree (the id must equal its folder)."""
    from ..strategy.validate import validate_file
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "strategies" / name / "v1.tsf.yaml"
        p.parent.mkdir(parents=True)
        p.write_text(text, encoding="utf-8")
        return [str(i).strip() for i in validate_file(p, root=Path(root)).errors]


# ---------------- writing ----------------

_refused: dict[tuple, str] = {}        # (formation, class, tested) -> why the validator refused it: not tried again until it is re-tested


def write_for(root: Path, fid: str, today: date | None = None, have: dict | None = None) -> str | None:
    """The strategy of one formation (by its file), or None: no recipe applies, or it has one. A string starting
    `not written` is the reason the validator refused it (listed in results/formations/STRATEGIES.md)."""
    root, today = Path(root), today or date.today()
    path = path_of(root, fid)                                   # formations/discovered/ too
    if not path.exists():
        return None
    f = load(path)
    got = classify(f)
    if not got or (fid, got[0]) in (written(root) if have is None else have):
        return None
    cls, why = got
    key = (fid, cls, str((f.get("results") or {}).get("tested")))
    if key in _refused:
        return _refused[key]
    name = free_name(root, fid)
    doc = build(f, name, cls, why, today)
    text = _dump(doc, f, name, cls, today)
    errors = _validate(root, doc, text, name)
    if errors:
        _refused[key] = f"not written: {'; '.join(errors[:2])}"[:300]
        return _refused[key]
    out = root / "strategies" / name / "v1.tsf.yaml"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8", newline="\n")
    from ..evolver.portfolio import add_family
    add_family(root, name, f"from formation {fid} {today}")
    log.info("formation %s (%s) -> strategy %s", fid, cls, name)
    return name


def write_all(root: Path, today: date | None = None) -> dict[str, str]:
    """Every formation's strategy that is missing: {formation id: the new family, or `not written: why`}; the
    page results/formations/STRATEGIES.md is rewritten when it changed."""
    root, out = Path(root), {}
    have = written(root)
    for p in files(root):
        try:
            got = write_for(root, p.stem, today, have)
            if got and not got.startswith("not written"):
                have = written(root)
        except Exception as e:                                     # noqa: BLE001  one broken file never stops the sweep
            got = f"not written: {type(e).__name__}: {e}"[:300]
        if got:
            out[p.stem] = got
    write_page(root, out)
    return out


def _failures(root: Path) -> dict[str, str]:
    """The formations that earn a strategy but whose file the validator refused, recomputed (cheap: a few)."""
    out = {}
    have = written(root)
    for p in files(Path(root)):
        try:
            got = classify(load(p))
        except Exception:                                          # noqa: BLE001
            continue
        if got and (p.stem, got[0]) not in have:
            out[p.stem] = got[0]
    return out


def write_page(root: Path, new: dict[str, str] | None = None) -> bool:
    """results/formations/STRATEGIES.md: the strategies made from formations, and the formations whose recipe the
    validator refused (for the Executor). True when written."""
    root, new = Path(root), new or {}
    have = written(root)
    rows = [f"| {fid} | {cls} | {fam} |" for (fid, cls), fam in sorted(have.items())]
    bad = {fid: why for fid, why in new.items() if why.startswith("not written")}
    for fid, cls in _failures(root).items():
        bad.setdefault(fid, f"not written ({cls}): refused by the validator earlier")
    lines = ["# Strategies made from formations", "",
             "The Lab writes a strategy from a formation's verdict by EXECUTOR.md task 4's recipe "
             "(src/tradelab/formations/to_strategy.py); the backfill tests it like any version.", "",
             "| formation | recipe | strategy |", "|---|---|---|", *(rows or ["| - | - | - |"]), "",
             "## Not written (the validator refused the file: the Executor fixes the formation or writes the strategy)", "",
             *([f"- {fid}: {why}" for fid, why in sorted(bad.items())] or ["- none"]), ""]
    text = "\n".join(lines)
    p = root / PAGE
    if p.exists() and p.read_text(encoding="utf-8") == text:
        return False
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")
    return True
