"""Reading a TSF file: the YAML document, `$param` values, and the per-track view after `overrides`."""
from __future__ import annotations

import copy
import re
from pathlib import Path

import yaml

VERSIONS = ("1.0", "1.1", "1.2")      # 1.2 (T-66): evolution role / fixed / constraints
TOP_10 = ("tsf", "meta", "market", "session", "params", "indicators", "filters", "open", "close", "risk",
          "evolution", "learn", "overrides", "python")
TOP_11 = ("evaluation", "rounding", "states", "shadow", "examples", "requirements")      # added by TSF 1.1
RESERVED_TOP = {"legs": "multi-leg / portfolio strategies (`legs:`) are reserved for a later TSF version"}
OVERRIDABLE = ("params", "session", "indicators", "filters", "close", "risk")
TRADING_TFS = ("M1", "M5", "M15", "M30", "H1", "H4")
ALL_TFS = TRADING_TFS + ("D1",)
OVERRIDE_KEY = re.compile(r"^(?:(?P<sym>[A-Z0-9]+))?(?:@(?P<tf>M1|M5|M15|M30|H1|H4|D1))?$")


class SpecError(ValueError):
    def __init__(self, code: str, message: str, path: str = ""):
        super().__init__(message)
        self.code, self.message, self.path = code, message, path


def load(path: Path | str) -> dict:
    try:
        doc = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    except yaml.YAMLError as e:
        raise SpecError("E_SCHEMA", f"not valid YAML: {e}".splitlines()[0]) from None
    if not isinstance(doc, dict):
        raise SpecError("E_SCHEMA", "the file must be a YAML mapping (tsf:, meta:, market: ...)")
    return doc


def version(doc: dict) -> str:
    return str(doc.get("tsf", ""))


def resolve(v, params: dict):
    """`$name` -> the params value (only a whole-string `$name`; expressions resolve their own)."""
    if isinstance(v, str) and v.startswith("$") and re.fullmatch(r"\$[A-Za-z_]\w*", v):
        name = v[1:]
        if name not in params:
            raise SpecError("E_SCHEMA", f"unknown parameter {v}")
        return params[name]
    return v


def deep_merge(base, over):
    if isinstance(base, dict) and isinstance(over, dict):
        out = dict(base)
        for k, v in over.items():
            out[k] = deep_merge(base.get(k), v) if k in base else copy.deepcopy(v)
        return out
    return copy.deepcopy(over)


def override_order(key: str) -> int:
    """base -> @TF -> SYMBOL -> SYMBOL@TF."""
    m = OVERRIDE_KEY.match(key)
    return 0 if m is None else (1 if not m["sym"] else 2 if not m["tf"] else 3)


def track_doc(doc: dict, symbol: str, tf: str) -> dict:
    """The document one track (symbol x timeframe) runs, with the matching overrides merged in."""
    out = {k: copy.deepcopy(v) for k, v in doc.items() if k != "overrides"}
    for key in sorted((doc.get("overrides") or {}), key=override_order):
        m = OVERRIDE_KEY.match(str(key))
        if not m or (not m["sym"] and not m["tf"]):
            continue
        if (m["sym"] and m["sym"] != symbol) or (m["tf"] and m["tf"] != tf):
            continue
        for section, val in (doc["overrides"][key] or {}).items():
            if section in OVERRIDABLE:
                out[section] = deep_merge(out.get(section) or ({} if section != "filters" else []), val)
    return out


def tracks(doc: dict) -> list[tuple[str, str]]:
    m = doc.get("market") or {}
    tfs = m.get("timeframes") or ([m["timeframe"]] if m.get("timeframe") else [])
    avoid = set(m.get("avoid") or [])
    return [(s, tf) for s in (m.get("symbols") or []) for tf in tfs if f"{s}@{tf}" not in avoid]


def identity(doc: dict) -> str:
    meta = doc.get("meta") or {}
    return f"{meta.get('id')}@v{meta.get('version')}"
