"""The analyzer's inputs: the Lab's journal (Part 1's typed tables), the backfill results (Part 2), the strategy
library and the control files. Read only; nothing here writes except the journal import catching up.
"""
from __future__ import annotations

import json
import logging
import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml
from sqlalchemy.engine import Engine

log = logging.getLogger("tradelab.analyzer")
CELL_FILE = re.compile(r"^(?P<symbol>[A-Z0-9]+)_(?P<tf>[A-Z]\d+)_(?P<period>\w+)\.json$")


@dataclass
class Journal:
    trades: list[dict] = field(default_factory=list)
    decisions: list[dict] = field(default_factory=list)
    orders: list[dict] = field(default_factory=list)
    drifts: list[dict] = field(default_factory=list)   # every market order that recorded its drift (A-25), all time
    opens: list[dict] = field(default_factory=list)
    events: list[dict] = field(default_factory=list)
    equity: list[dict] = field(default_factory=list)
    variants: list[dict] = field(default_factory=list)
    hash_changed: list[dict] = field(default_factory=list)


def journal(engine: Engine, since: str | None = None, sync: bool = True, signals_since: str | None = None) -> Journal:
    """Every row kind the reports need, oldest first: all trades, opens and equity rows (one per 15 min);
    orders and events from `since` (they only feed the recent health and flags), and of the older orders only those
    that recorded their `drift` (the measured costs, costs.py); of the decisions only the signals
    (W-SPREAD's, flags.py; the twin check's signal bars, twin.py) from `signals_since` (default `since`), streamed: every other decision is let go as it is
    read (T-162). `sync` first imports raw rows the typed tables don't have yet (the same idempotent import lab-sync
    runs after every pull)."""
    from ..journal import Journal as Importer, read
    changed = []
    if sync:
        try:
            changed = Importer(engine).sync().get("hash_changed") or []
        except Exception:                              # a failed import must not stop the reports
            log.exception("journal import")
    return Journal(trades=read.trades(engine), decisions=read.decisions(engine, signals_since or since, signals=True),
                   orders=read.orders(engine, since),
                   drifts=read.orders(engine, keep=lambda r: r.get("drift") is not None),
                   opens=read.opens(engine), events=read.events(engine, since), equity=read.equity(engine),
                   variants=read.variants(engine), hash_changed=changed)


def backtest_groups(data: Path, costs_v: int | None = None):
    """Part 2's finished cells, one version at a time: yields the cells of data/research/backfill/<family>/v<N>/
    (<SYMBOL>_<TF>_<PERIOD>.json). Each cell holds its whole trade log, so a caller works through one version and
    lets it go before the next (T-162: all versions at once held over a GB). Holdout cells (HO) are never read:
    the holdout stays sealed (docs/EVOLUTION.md §4). With `costs_v`, a cell measured under an older cost model is
    left out (the backfill runs it again; its numbers must not mix with the new ones); a kept old result
    (`*.costs_v<N>.json`) is never read."""
    root = data / "research" / "backfill"
    for vdir in sorted(root.glob("*/v*")):
        if not vdir.is_dir():
            continue
        try:
            version = int(vdir.name[1:])
        except ValueError:
            continue
        out = []
        for p in sorted(vdir.glob("*.json")):
            m = CELL_FILE.match(p.name)
            if not m or m["period"] == "HO":
                continue
            try:
                doc = json.loads(p.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            if costs_v is not None and int(doc.get("costs_v") or 1) < costs_v:
                continue
            fam = vdir.parent.name
            out.append({**doc, "family": fam, "version": version, "variant": f"{fam}@v{version}",
                        "symbol": m["symbol"], "tf": m["tf"], "period": m["period"]})
        if out:
            yield out


def backtests(data: Path, costs_v: int | None = None) -> list[dict]:
    """Every finished cell at once (backtest_groups, flattened): only for small callers and tests; the analyzer's
    run goes version by version."""
    return [c for cs in backtest_groups(data, costs_v) for c in cs]


def _yaml(p: Path) -> dict:
    try:
        return yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        return {}


ADJUSTED_NAME = re.compile(r"\[ADJUSTED:\s*([^\]()]+?)\s*(?:\(|\])")


def library(root: Path) -> dict[str, dict]:
    """The strategy families: {family: {scope, base, adjusted_for, description, versions: {n: meta}}}."""
    fams: dict[str, dict] = {}
    for p in sorted((root / "strategies").glob("*/v*.tsf.yaml")):
        if "_inbox" in p.parts:
            continue
        doc = _yaml(p)
        meta = doc.get("meta") or {}
        fam = str(meta.get("id") or p.parent.name)
        try:
            v = int(meta.get("version") or p.name.split(".")[0][1:])
        except ValueError:
            continue
        scope = meta.get("scope") or {}
        desc = " ".join(str(meta.get("description") or meta.get("name") or "").split())
        f = fams.setdefault(fam, {"id": fam, "versions": {}})
        f["versions"][v] = {"name": meta.get("name"), "symbols": (doc.get("market") or {}).get("symbols") or [],
                            "timeframes": (doc.get("market") or {}).get("timeframes") or []}
        if v >= max(f["versions"]):                        # the newest version describes the family
            adj = scope.get("adjusted_for")
            name = ADJUSTED_NAME.search(desc)
            f.update(scope="adjusted" if scope.get("type") == "adjusted" else "general", base=scope.get("base"),
                     description=desc, adjusted_for=None if not adj else {
                         "group": adj.get("group"), "name": name.group(1).strip() if name else adj.get("group"),
                         "symbols": list(adj.get("symbols") or [])})
    return fams


def portfolio(root: Path) -> dict[str, dict]:
    return (_yaml(root / "control" / "portfolio.yaml").get("families") or {})


def evolution(root: Path) -> dict:
    return _yaml(root / "control" / "evolution.yaml")


def safety(root: Path) -> dict:
    return _yaml(root / "control" / "safety.yaml")


def model_costs(root: Path) -> dict[str, dict]:
    return {str(k): v for k, v in (_yaml(root / "config" / "costs.yaml").get("symbols") or {}).items()}


def schedule(root: Path) -> dict:
    return _yaml(root / "control" / "bot.yaml").get("schedule") or {}
