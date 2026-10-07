"""Every formation file must follow formations/README.md, and its `detect` must run in the strategy engine.

The detect expressions use the same TSF expressions and indicators as strategies, so each formation is
wrapped in a throw-away TSF strategy (entry = detect, a 1-ATR stop) and put through `tradelab validate`:
the expressions compile on every symbol x timeframe, and the synthetic run finds runtime errors.
"""
import re
from pathlib import Path

import pytest
import yaml

from tradelab.strategy.validate import validate_file

ROOT = Path(__file__).resolve().parents[2]
FILES = sorted([*(ROOT / "formations").glob("*.yaml"), *(ROOT / "formations/discovered").glob("*.yaml")])
ACTIVE = set(yaml.safe_load((ROOT / "control/symbols.yaml").read_text(encoding="utf-8"))["active"])

KINDS = {"reversal", "continuation", "breakout", "timing", "flow"}
SOURCES = {"paper", "book", "lead", "practitioner", "discovered", "inverted", "widened"}   # inverted: written by the Formationer (T-42); widened: the more-data retest
STATUS = {"untested", "testing", "confirmed", "rejected", "needs_more_data"}
REQUIRED = ("formation", "id", "name", "kind", "source", "description", "market", "detect", "claim", "status")


def load(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def as_strategy(f: dict) -> dict:
    """The formation as a minimal TSF 1.1 strategy: detect -> entry trigger."""
    ses = f.get("session") or {}
    session = {"timezone": ses.get("timezone", "UTC"), "entry_windows": ses.get("windows") or [["00:00", "23:59"]],
               "max_hold": "2d", "flatten": {"before_weekend": True}}
    if ses.get("days"):
        session["days"] = ses["days"]
    indicators = dict(f.get("indicators") or {})
    indicators.setdefault("atr", {"fn": "atr", "length": 14})
    syms = f["market"]["symbols"]
    return {
        "tsf": "1.1",
        "meta": {"id": f"formation_{f['id']}", "version": 1, "name": f["name"], "author": "formation-check",
                 "created": "2026-09-29", "scope": {"type": "general"},
                 "description": f"[GENERAL] Works on: {', '.join(syms)}.\nFormation check.",
                 "tags": [], "lineage": {"parent": None, "origin": "lab", "changes": []}},
        "market": {k: v for k, v in f["market"].items() if k in ("symbols", "timeframes", "context_timeframes")},
        "session": session,
        "params": dict(f.get("params") or {}),
        "indicators": indicators,
        "open": {side: {"trigger": cond, "order": {"type": "market"}} for side, cond in f["detect"].items()},
        "close": {"stop_loss": {"atr": 1.0}},
    }


def test_formations_exist():
    assert len(FILES) >= 1


@pytest.mark.parametrize("path", FILES, ids=lambda p: p.stem)
def test_schema(path):
    f = load(path)
    missing = [k for k in REQUIRED if k not in f]
    assert not missing, f"missing keys: {missing}"
    assert str(f["formation"]) == "1", "formation: is the format version, \"1\""
    assert f["id"] == path.stem and re.fullmatch(r"[a-z0-9_]+", f["id"])
    assert f["kind"] in KINDS
    assert f["status"] in STATUS
    src = f["source"]
    assert src.get("type") in SOURCES and src.get("ref") and src.get("summary")
    assert set(f["detect"]) <= {"long", "short"} and f["detect"], "detect needs long and/or short"
    assert set(f["market"]["symbols"]) <= ACTIVE, "only symbols in control/symbols.yaml"
    claim = f["claim"]
    assert claim.get("horizon") or claim.get("horizon_bars"), "a claim needs a horizon"
    assert claim.get("direction") in ("with", "against")
    assert isinstance(claim.get("move_atr"), (int, float)) and claim["move_atr"] > 0


@pytest.mark.parametrize("path", FILES, ids=lambda p: p.stem)
def test_detect_runs_in_the_engine(path, tmp_path):
    doc = as_strategy(load(path))
    scratch = tmp_path / "v1.tsf.yaml"
    scratch.write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")
    rep = validate_file(scratch, root=ROOT)
    assert rep.ok, "\n".join(str(i) for i in rep.errors)
